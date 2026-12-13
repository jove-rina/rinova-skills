#!/usr/bin/env python3
"""Maintainer check for the project-role templates. Not used during installation.

1. The zh-CN and en template sets have matching files, identical @if/@else/@end
   sequences, and the same placeholders.
2. Every condition and placeholder used in the templates is documented in both
   generate references (or the options references).
3. A reference renderer generates output for several fixture configs into a
   temporary directory, then checks it against the self-check in generate.md:
   no leftovers, size limits, links resolve, a single language, no traces of
   unselected roles.

Usage: python3 scripts/verify.py [--keep DIR]
"""
import argparse
import difflib
import pathlib
import re
import shutil
import sys
import tempfile

ROOT = pathlib.Path(__file__).resolve().parent.parent
TPL = ROOT / 'templates'
REF = ROOT / 'references'
VERSION_RE = re.compile(r'\*\*(\d+\.\d+\.\d+)\*\*')

# zh-CN template -> en template, and the condition under which it is generated.
PAIRS = {
    'AGENTS.template.md': ('AGENTS.template.md', 'True'),
    'agents-docs/角色与分工.md': ('agents-docs/roles.md', 'True'),
    'agents-docs/文档结构.md': ('agents-docs/doc-structure.md', 'True'),
    'agents-docs/工作流程.md': ('agents-docs/workflow.md', 'True'),
    'agents-docs/日志与提交.md': ('agents-docs/logs-and-commits.md', 'True'),
    'agents-docs/里程碑.md': ('agents-docs/milestones.md', 'milestones'),
    'agents-docs/测试.md': ('agents-docs/testing.md', 'test.any || role.test'),
    'agents-docs/注释.md': ('agents-docs/comments.md', 'comments.jsdoc'),
    'agents-docs/templates/日志模板.md': ('agents-docs/templates/log.md', 'True'),
    'agents-docs/templates/README模板.md': ('agents-docs/templates/readme.md', 'True'),
    'agents-docs/templates/里程碑README模板.md': ('agents-docs/templates/milestone-readme.md', 'milestones'),
    'agents-docs/templates/测试报告模板.md': ('agents-docs/templates/test-report.md', 'role.test'),
}
# Placeholders that exist in only one template set on purpose.
ONLY_ZH = {'lang.filename'}

MARK = re.compile(r'<!-- @(if [^>]*?|else|end) -->')
PH = re.compile(r'\{\{([^}]+)\}\}')
ATOM = re.compile(r'\b[a-z][a-z0-9_]*(?:\.[a-z0-9_]+)*')

ROLES = ['product', 'design', 'develop', 'test']
NAMES = {
    'zh-CN': {'product': '产品', 'design': '设计', 'develop': '开发', 'test': '测试'},
    'en': {'product': 'PM', 'design': 'Designer', 'develop': 'Developer', 'test': 'Tester'},
}
# en / zh-CN spellings -> canonical values (see "zh-CN / en values" in options.md).
CANON = {
    '项目级': 'project', '模块级': 'module', '两者': 'both',
    '启用': 'on', '不启用': 'off',
    '单元测试': 'unit', '单元测试 + E2E': 'unit + E2E', 'unit + e2e': 'unit + E2E', 'e2e': 'E2E',
    '每步一篇': 'per step', '同类合并': 'merged',
    '自行提交': 'auto commit', '不提交': 'no commit',
    '不约定': 'none', '无': 'none', '中文': 'Chinese', '英文': 'English',
}

FIXTURES = {
    'zh-default': dict(locale='zh-CN', roles='product design develop test', **{
        'lang.comm': '简体中文', 'lang.doc': '简体中文', 'lang.filename': '中文',
        'doc.scope': '项目级', 'milestones': '启用', 'test.kind': '单元测试',
        'test.unit_location': '与源码同目录 `*.test.ts`', 'test.unit_cmd': 'pnpm vitest related --run',
        'test.unit_full_cmd': 'pnpm test', 'test.exclude': '无',
        'check.lint': 'pnpm eslint', 'check.type': 'pnpm tsc --noEmit', 'check.build': 'pnpm build',
        'log.granularity': '同类合并', 'git.commit': '自行提交', 'comments': '不约定', 'project.coding_rules': '无'}),
    'en-lean': dict(locale='en', roles='develop test', **{
        'lang.comm': 'English', 'lang.doc': 'English',
        'doc.scope': 'module', 'milestones': 'off', 'test.kind': 'unit + E2E',
        'test.unit_location': '`__tests__/*.test.tsx` in the module', 'test.unit_cmd': 'pnpm vitest related --run',
        'test.unit_full_cmd': 'pnpm test', 'test.e2e_location': '`e2e/*.spec.ts`',
        'test.e2e_tool': 'Playwright against Storybook', 'test.e2e_cmd': 'pnpm e2e', 'test.exclude': 'stories/',
        'check.lint': 'pnpm eslint', 'check.type': 'pnpm tsc --noEmit', 'check.build': 'pnpm build',
        'log.granularity': 'per step', 'git.commit': 'auto commit', 'comments': 'JSDoc',
        'project.coding_rules': 'CONTRIBUTING.md'}),
    'zh-edge': dict(locale='zh-CN', roles='develop', **{
        'lang.comm': '简体中文', 'lang.doc': '简体中文', 'lang.filename': '英文',
        'doc.scope': '两者', 'milestones': '启用', 'test.kind': '不启用',
        'check.lint': '无', 'check.type': '无', 'check.build': '无',
        'log.granularity': '同类合并', 'git.commit': '不提交', 'comments': '不约定', 'project.coding_rules': '无'}),
    'zh-nocmd': dict(locale='zh-CN', roles='product design develop', **{
        'lang.comm': '简体中文', 'lang.doc': '简体中文', 'lang.filename': '中文',
        'doc.scope': '项目级', 'milestones': '启用', 'test.kind': '单元测试 + E2E',
        'test.unit_location': '`tests/unit/*.test.js`', 'test.unit_cmd': '无', 'test.unit_full_cmd': '无',
        'test.e2e_location': '`tests/e2e/*.spec.js`', 'test.e2e_tool': 'Playwright', 'test.e2e_cmd': '无',
        'test.exclude': '无', 'check.lint': '无', 'check.type': '无', 'check.build': '无',
        'log.granularity': '同类合并', 'git.commit': '自行提交', 'comments': '不约定', 'project.coding_rules': '无'}),
    'en-docs-only': dict(locale='en', roles='product test', **{
        'lang.comm': 'English', 'lang.doc': 'English',
        'doc.scope': 'project', 'milestones': 'off', 'test.kind': 'off',
        'log.granularity': 'merged', 'git.commit': 'auto commit', 'comments': 'none', 'project.coding_rules': 'none'}),
    'en-full': dict(locale='en', roles='product design develop test', **{
        'lang.comm': 'Simplified Chinese', 'lang.doc': 'English',
        'doc.scope': 'both', 'milestones': 'on', 'test.kind': 'unit + E2E',
        'test.unit_location': 'next to the source, `*.test.ts`', 'test.unit_cmd': 'npm test --',
        'test.unit_full_cmd': 'npm test', 'test.e2e_location': '`e2e/*.spec.ts`', 'test.e2e_tool': 'Playwright',
        'test.e2e_cmd': 'npm run e2e', 'test.exclude': 'playground/',
        'check.lint': 'npm run lint', 'check.type': 'npm run typecheck', 'check.build': 'none',
        'log.granularity': 'merged', 'git.commit': 'auto commit', 'comments': 'docs/comments.md',
        'project.coding_rules': '.cursor/rules/'}),
}
COMMON = {
    'project.name': 'demo', 'project.summary': 'demo project', 'project.stack': 'TypeScript',
    'doc.root': 'docs/', 'doc.module_dir': '__docs__', 'log.timezone': 'Asia/Shanghai',
    'git.convention': 'Conventional Commits', 'agents_dir': 'docs/agents/',
    'doc.module_map': '| Kind | Directory | UI |\n  | --- | --- | --- |\n  | Package | `packages/*` | yes |',
}

errors = []


def fail(msg):
    errors.append(msg)
    print('  FAIL', msg)


def markers(text):
    return [m.group(1).strip() for m in MARK.finditer(text)]


def placeholders(text):
    return {k for k in PH.findall(text) if not k.startswith('link.')}


def check_parity():
    print('[1] template parity')
    for loc, files in (('zh-CN', set(PAIRS)), ('en', {e for e, _ in PAIRS.values()})):
        actual = {str(p.relative_to(TPL / loc)) for p in (TPL / loc).rglob('*.md')}
        for f in sorted(actual - files):
            fail(f'{loc}: unexpected template {f}')
        for f in sorted(files - actual):
            fail(f'{loc}: missing template {f}')
    for zh, (en, _) in PAIRS.items():
        a, b = (TPL / 'zh-CN' / zh), (TPL / 'en' / en)
        if not (a.exists() and b.exists()):
            continue
        ta, tb = a.read_text(), b.read_text()
        ma, mb = markers(ta), markers(tb)
        if ma != mb:
            diff = '\n      '.join(difflib.unified_diff(ma, mb, 'zh-CN', 'en', lineterm='', n=1))
            fail(f'markers differ: {zh} vs {en}\n      {diff}')
        pa, pb = placeholders(ta) - ONLY_ZH, placeholders(tb)
        if pa != pb:
            fail(f'placeholders differ: {zh} vs {en}: zh-only {sorted(pa - pb)}, en-only {sorted(pb - pa)}')
    print('  done')


def check_documented():
    print('[2] conditions and placeholders are documented')
    gen = {loc: (REF / name).read_text() for loc, name in (('en', 'generate.md'), ('zh-CN', 'generate.zh-CN.md'))}
    opt = {loc: (REF / name).read_text() for loc, name in (('en', 'options.md'), ('zh-CN', 'options.zh-CN.md'))}
    atoms, keys = set(), set()
    for p in TPL.rglob('*.md'):
        t = p.read_text()
        for m in markers(t):
            if m.startswith('if '):
                atoms |= set(ATOM.findall(m[3:]))
        keys |= placeholders(t)
    for loc in gen:
        for a in sorted(atoms):
            if f'`{a}`' not in gen[loc]:
                fail(f'condition `{a}` is not documented in {loc} generate')
        for k in sorted(keys):
            if f'{{{{{k}}}}}' not in gen[loc] and f'`{k}`' not in opt[loc]:
                fail(f'placeholder {{{{{k}}}}} is not documented in {loc} generate/options')
    versions = {loc: VERSION_RE.search(t).group(1) for loc, t in gen.items()}
    if len(set(versions.values())) != 1:
        fail(f'protocol versions differ: {versions}')
    print('  done')
    return versions['en']


def filename_map():
    text = (REF / 'generate.zh-CN.md').read_text()
    section = text.split('## 五、文件名映射', 1)[1].split('\n## ', 1)[0]
    rows = re.findall(r'^\| (\S+\.md) \| (\S+\.md) \|$', section, re.M)
    return dict(rows)


def build(fx, version):
    loc = fx['locale']
    zh = loc == 'zh-CN'
    cfg = {**COMMON, **fx}
    canon = {k: CANON.get(v, v) for k, v in cfg.items() if isinstance(v, str)}
    roles = [r for r in ROLES if r in fx['roles'].split()]
    name = NAMES[loc]
    none = '无' if zh else 'none'
    is_set = lambda k: canon.get(k, 'none') != 'none'
    scope, kind = canon['doc.scope'], canon['test.kind']
    c = {f'role.{r}': r in roles for r in ROLES}
    c.update({
        'scope.project': scope == 'project', 'scope.module': scope == 'module', 'scope.both': scope == 'both',
        'has.module': scope != 'project', 'milestones': canon['milestones'] == 'on',
        'test.unit': kind in ('unit', 'unit + E2E'), 'test.e2e': kind in ('E2E', 'unit + E2E'), 'test.any': kind != 'off',
        'log.step': canon['log.granularity'] == 'per step', 'log.merge': canon['log.granularity'] == 'merged',
        'git.commit': canon['git.commit'] == 'auto commit',
        'comments.jsdoc': canon['comments'] == 'JSDoc', 'comments.file': canon['comments'] not in ('JSDoc', 'none'),
        'filename.en': (not zh) or canon.get('lang.filename') == 'English',
        'has.coding_rules': is_set('project.coding_rules'), 'has.exclude': is_set('test.exclude'),
        'has.checks': any(is_set(k) for k in ('check.lint', 'check.type', 'check.build')),
        'has.unit_cmd': is_set('test.unit_cmd'), 'has.e2e_cmd': is_set('test.e2e_cmd'),
    })
    sep, isep = ('、', '；') if zh else (', ', '; ')
    infer = ({'product': '写需求 → 产品', 'design': '出视觉稿 → 设计', 'develop': '改代码、写单测 → 开发',
              'test': '执行测试、写 E2E、出报告 → 测试'} if zh else
             {'product': 'writing requirements → PM', 'design': 'producing mockups → Designer',
              'develop': 'changing code or writing unit tests → Developer',
              'test': 'running tests, writing E2E or test reports → Tester'})
    nobody = '用户' if zh else 'the user'
    nxt = {r: (name[roles[i + 1]] if zh else 'the ' + name[roles[i + 1]]) if i + 1 < len(roles) else nobody
           for i, r in enumerate(roles)}
    v = {k: cfg[k] for k in cfg if isinstance(cfg[k], str)}
    for k in ('test.unit_cmd', 'test.unit_full_cmd', 'test.e2e_cmd', 'check.lint', 'check.type', 'check.build',
              'test.exclude', 'project.coding_rules'):
        v.setdefault(k, none)
    mod = '<模块>' if zh else '<module>'
    root, mdir = cfg['doc.root'], cfg['doc.module_dir']
    v.update({
        'version': version, 'roles': sep.join(name[r] for r in roles),
        'roles.list': sep.join(name[r] for r in roles), 'roles.chain': ' → '.join(name[r] for r in roles),
        'roles.infer': isep.join(infer[r] for r in roles),
        'next.product': nxt.get('product', nobody), 'next.design': nxt.get('design', nobody),
        'next.develop': nxt.get('develop', nobody),
        'owner.readme': name['develop'] if 'develop' in roles else name[roles[0]],
        'roles.dirs': sep.join((f'`{r}`（{name[r]}）' if zh else f'`{r}` ({name[r]})') for r in roles),
        'doc.base': (f'`{root}`' if scope == 'project' else f'`{mod}/{mdir}/`' if scope == 'module' else
                     (f'`{root}`（项目层）或 `{mod}/{mdir}/`（模块层）' if zh else
                      f'`{root}` (project level) or `{mod}/{mdir}/` (module level)')),
    })
    return c, v, roles, none


def evaluate(expr, c):
    def atom(m):
        key = m.group(0)
        if key not in c:
            raise KeyError(f'unknown condition {key}')
        return f' {c[key]} '
    py = ATOM.sub(atom, expr).replace('&&', ' and ').replace('||', ' or ').replace('!', ' not ')
    return eval(py, {'__builtins__': {}}, {})


def render(text, c, v, none, link_prefix):
    text = re.sub(r'^[ \t]*<!-- #.*?-->[ \t]*\n', '', text, flags=re.M)
    text = re.sub(r'^[ \t]*(<!-- @(?:if [^>]*?|else|end) -->)[ \t]*\n', r'\1', text, flags=re.M)
    out, stack, pos = [], [], 0
    for m in MARK.finditer(text):
        if all(stack):
            out.append(text[pos:m.start()])
        tok = m.group(1).strip()
        if tok.startswith('if '):
            stack.append(evaluate(tok[3:], c))
        elif tok == 'else':
            stack[-1] = not stack[-1]
        else:
            if not stack:
                raise ValueError('unbalanced @end')
            stack.pop()
        pos = m.end()
    if stack:
        raise ValueError('unbalanced @if')
    out.append(text[pos:])
    s = ''.join(out)
    s = PH.sub(lambda m: (link_prefix + m.group(1)[5:] + '.md') if m.group(1).startswith('link.')
               else v.get(m.group(1), m.group(0)), s)
    empty = f'`{none}`'
    if '<!-- project-role:config BEGIN' in s:
        head, tail = s.split('<!-- project-role:config BEGIN', 1)
        head = '\n'.join(l for l in head.split('\n') if empty not in l)
        s = head + '<!-- project-role:config BEGIN' + tail.replace(empty, none)
    else:
        s = '\n'.join(l for l in s.split('\n') if empty not in l)
    s = re.sub(r'\n{3,}', '\n\n', s)
    lines, n, code = s.split('\n'), 0, False
    for i, l in enumerate(lines):
        if l.startswith('```'):
            code = not code
        m = re.match(r'^(\d+)\. ', l)
        if not code and m:
            n += 1
            lines[i] = f'{n}. ' + l[m.end():]
        elif not code and l.strip() and not l.startswith('   '):
            n = 0
    return '\n'.join(lines)


def generate(fx_name, fx, out, version):
    c, v, roles, none = build(fx, version)
    loc = fx['locale']
    zh = loc == 'zh-CN'
    rename = filename_map() if zh and c['filename.en'] else {}
    rename = dict(sorted(rename.items(), key=lambda kv: -len(kv[0])))
    header = (f'<!-- 由 project-role {version} 生成。要改规则，请改 AGENTS.md 的「协作配置」后让 AI 重新生成，不要手改本文件。 -->'
              if zh else
              f'<!-- Generated by project-role {version}. To change the rules, edit "Collaboration config" in AGENTS.md and ask the AI to regenerate. Do not edit this file by hand. -->')
    agents_dir = v['agents_dir']
    for zh_name, (en_name, cond) in PAIRS.items():
        if not evaluate(cond, c):
            continue
        src = zh_name if zh else en_name
        is_root = src == 'AGENTS.template.md'
        s = render((TPL / loc / src).read_text(), c, v, none, agents_dir if is_root else '')
        for a, b in rename.items():
            s = s.replace(a, b)
        dst = 'AGENTS.md' if is_root else agents_dir + src[len('agents-docs/'):]
        for a, b in rename.items():
            dst = dst.replace(a, b)
        if not is_root:
            s = header + '\n' + s
        p = out / dst
        p.parent.mkdir(parents=True, exist_ok=True)
        p.write_text(s)
    return roles


def check_output(fx_name, fx, out, roles):
    loc = fx['locale']
    files = list(out.rglob('*.md'))
    for f in files:
        t = f.read_text()
        rel = f.relative_to(out)
        for pat in ('{{', '@if', '@else', '@end', '<!-- #'):
            if pat in t:
                fail(f'{fx_name}: leftover "{pat}" in {rel}')
        limit = 8192 if rel.name == 'AGENTS.md' else 12288
        if len(t.encode()) > limit:
            fail(f'{fx_name}: {rel} is {len(t.encode())} bytes (limit {limit})')
        for m in re.finditer(r'\]\(([^)#:]+\.md)\)', t):
            if not (f.parent / m.group(1)).exists():
                fail(f'{fx_name}: broken link {m.group(1)} in {rel}')
        if loc == 'en' and re.search(r'[\u4e00-\u9fff]', t):
            fail(f'{fx_name}: Chinese text in English output {rel}')
        for r in set(ROLES) - set(roles):
            n = NAMES[loc][r]
            for pat in (f'| {n} |', f'← {n}', f'logs/{r}/'):
                if pat in t:
                    fail(f'{fx_name}: unselected role trace "{pat}" in {rel}')
    size = (out / 'AGENTS.md').stat().st_size
    print(f'  ok {fx_name}: {len(files)} files, AGENTS.md {size} bytes')


def main():
    ap = argparse.ArgumentParser(description=__doc__.split('\n')[0])
    ap.add_argument('--keep', help='write generated output to this directory and keep it')
    args = ap.parse_args()
    check_parity()
    version = check_documented()
    print('[3] render fixtures')
    base = pathlib.Path(args.keep) if args.keep else pathlib.Path(tempfile.mkdtemp(prefix='project-role-'))
    try:
        for name, fx in FIXTURES.items():
            out = base / name
            shutil.rmtree(out, ignore_errors=True)
            try:
                roles = generate(name, fx, out, version)
            except (KeyError, ValueError) as e:
                fail(f'{name}: render error: {e}')
                continue
            check_output(name, fx, out, roles)
    finally:
        if not args.keep:
            shutil.rmtree(base, ignore_errors=True)
    if errors:
        print(f'\n{len(errors)} problem(s) found')
        sys.exit(1)
    print('\nall checks passed' + (f'; output kept in {base}' if args.keep else ''))


if __name__ == '__main__':
    main()
