"""Shared code for publish-status.py and check-status.py (the status site's one-command rebuild and its guard).

Sources, all in the hub checkout (default: the sibling folder shaw-plugin-dashboard):
  component PMBooks on main      counts (the hub skill's status_patch.py and pmbook_points.py)
  .claude/queue.md               queue.md, byte for byte, and queue-data.js
  docs/leftovers.md on main      deploymentBacklog rows and waitingOnOthers
  docs/hub/status-plan.json      phases, milestones, buildCompletedOn, buildDoneOn, the backlog's public wording
  refs/tags/deploy/uat|prod      the deploy log in uat-data.js
and, in this repo, uat-notes.json and uat-status.json (folded into uat-data.js).
"""
import datetime as dt
import glob
import json
import os
import re
import subprocess
import sys

for _s in (sys.stdout, sys.stderr):
    try:
        _s.reconfigure(encoding='utf-8', errors='replace')
    except (AttributeError, ValueError):
        pass

SITE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DEFAULT_HUB = os.path.join(os.path.dirname(SITE), 'shaw-plugin-dashboard')
MAIN = 'main'
QUEUE_SRC = '.claude/queue.md'
LEFTOVERS_SRC = 'docs/leftovers.md'
PLAN_SRC = 'docs/hub/status-plan.json'

# Files this repo's status pages read; every one carries the run's stamp.
DATA_FILES = ['status.json', 'queue.md', 'queue-data.js', 'uat-data.js', 'uat-notes.json', 'uat-status.json']
PAGES = ['status.html', 'index.html', 'queue.html']
# The one stamp formatter every page uses, and the call each page makes to show the run's stamp.
STAMP_FN = ('function stamp(iso){return new Date(iso).toLocaleString("en-AU",{timeZone:"Australia/Sydney",day:"numeric",'
            'month:"short",year:"numeric",hour:"numeric",minute:"2-digit",timeZoneName:"short"});}')
PAGE_STAMP_CALL = {'status.html': 'stamp(S.updatedAt)', 'index.html': 'stamp(d.generated)',
                   'queue.html': 'stamp(window.QUEUE_PUBLISHED)'}

ID_TOKEN = re.compile(r'\b[A-Z]+(?:-[A-Z]+)*-[A-Z]-\d+\b')
DATE = re.compile(r'\b(\d{4}-\d{2}-\d{2})\b')


class SourceError(Exception):
    pass


def now_stamp():
    return dt.datetime.now().astimezone().replace(microsecond=0).isoformat()


def parse_time(s):
    return dt.datetime.fromisoformat(s)


# ---- git ---------------------------------------------------------------------------------------------------------

def git(root, *args, check=True):
    r = subprocess.run(['git', '-C', root, *args], capture_output=True)
    if check and r.returncode != 0:
        raise SourceError(f'git {" ".join(args)} failed in {root}: {r.stderr.decode("utf-8", "replace").strip()}')
    return r.stdout.decode('utf-8', 'replace')


def git_show(root, path, rev=MAIN):
    r = subprocess.run(['git', '-C', root, 'show', f'{rev}:{path}'], capture_output=True)
    if r.returncode != 0:
        raise SourceError(f'{path} is not on {rev} in {root}')
    return r.stdout.decode('utf-8')


def last_commit(root, paths, rev=MAIN):
    """Committer time of the last commit on rev's first-parent line that touched any of paths (a merge counts
    when it lands, not when its branch commit was made)."""
    out = git(root, 'log', '-1', '--first-parent', '--format=%cI', rev, '--', *paths).strip()
    return parse_time(out) if out else None


def dirty(root, path):
    return bool(git(root, 'status', '--porcelain', '--', path).strip())


# ---- the hub skill's counting scripts ----------------------------------------------------------------------------

def skill_scripts(explicit=None):
    """Folder holding status_patch.py and pmbook_points.py: --patcher-dir, STATUS_PATCHER_DIR, the active
    account's skill folder (CLAUDE_CONFIG_DIR), then ~/.claude and every ~/.claude-* account."""
    tail = os.path.join('skills', 'plugin-orchestrator-hub', 'scripts')
    home = os.path.expanduser('~')
    cands = [explicit, os.environ.get('STATUS_PATCHER_DIR')]
    if os.environ.get('CLAUDE_CONFIG_DIR'):
        cands.append(os.path.join(os.environ['CLAUDE_CONFIG_DIR'], tail))
    cands.append(os.path.join(home, '.claude', tail))
    cands += sorted(glob.glob(os.path.join(home, '.claude-*', tail)))
    for c in cands:
        if c and os.path.isfile(os.path.join(c, 'status_patch.py')) and os.path.isfile(os.path.join(c, 'pmbook_points.py')):
            return c
    raise SourceError('status_patch.py / pmbook_points.py not found; pass --patcher-dir')


def pmbook_module(scripts_dir):
    if scripts_dir not in sys.path:
        sys.path.insert(0, scripts_dir)
    import pmbook_points
    return pmbook_points


def counted_components(hub, pm):
    """[(statusName, [pmbook paths incl. archives], counts)] for every counted component, at main."""
    global _PM, _HUB
    _PM, _HUB = pm, hub
    cfg, rev, comps = pm.components(hub)
    out = []
    for c, books in comps:
        r = pm.count(hub, rev, books)
        if any('not found' in u for u in r['uncounted']):
            raise SourceError(f"{c['statusName']}: " + '; '.join(u for u in r['uncounted'] if 'not found' in u))
        out.append((c['statusName'], r['files'], r))
    return cfg, out


# ---- markdown tables ---------------------------------------------------------------------------------------------

def _clean(cell):
    return re.sub(r'[*`_]', '', cell).strip()


def _cells(line):
    return [c.strip() for c in line.strip().strip('|').split('|')]


def _is_sep(line):
    s = line.strip()
    return s.startswith('|') and set(s.replace('|', '').strip()) <= set('-: ')


def tables(text):
    """Yield (h2, h3, header, rows) per markdown table; header lower-cased and cleaned, rows as dicts."""
    h2 = h3 = ''
    lines = text.splitlines()
    i = 0
    while i < len(lines):
        s = lines[i].strip()
        if s.startswith('## '):
            h2, h3 = s[3:].strip(), ''
        elif s.startswith('### '):
            h3 = s[4:].strip()
        elif s.startswith('|') and i + 1 < len(lines) and _is_sep(lines[i + 1]):
            header = [_clean(c).lower() for c in _cells(s)]
            rows = []
            i += 2
            while i < len(lines) and lines[i].strip().startswith('|'):
                cells = _cells(lines[i])
                if len(cells) != len(header):
                    raise SourceError(f'table row has {len(cells)} cells, header has {len(header)}: {lines[i].strip()[:80]}')
                rows.append(dict(zip(header, cells)))
                i += 1
            yield h2, h3, header, rows
            continue
        i += 1


# ---- docs/leftovers.md -------------------------------------------------------------------------------------------

def parse_leftovers(text):
    """{'stack': [{key, phase, item, size, owner, status}], 'waiting': [ref], 'plan': [(start, end)]}"""
    stack, waiting, plan = [], [], []
    seen_stack = seen_waiting = False
    for h2, h3, header, rows in tables(text):
        if h2 == 'The stack' and 'id' in header:
            seen_stack = True
            for need in ('item', 'size', 'owner', 'status'):
                if need not in header:
                    raise SourceError(f'leftovers.md "{h3}" table has no {need} column')
            for r in rows:
                rid = _clean(r['id'])
                if re.search(r'[A-Za-z0-9]', rid):
                    key = rid
                else:
                    m = ID_TOKEN.search(_clean(r['item']))
                    if not m:
                        raise SourceError(f'leftovers.md "{h3}": a row has no ID and names no item ID: {r["item"][:60]}')
                    key = m.group(0)
                sm = re.match(r'\s*(\d+(?:\.\d+)?)\s*$', _clean(r['size']))
                size = None
                if sm:
                    v = float(sm.group(1))
                    size = int(v) if v.is_integer() else v
                stack.append({'key': key, 'phase': h3, 'item': _clean(r['item']), 'size': size,
                              'owner': _clean(r['owner']), 'status': _clean(r['status'])})
        elif h2 == 'Waiting on others':
            seen_waiting = True
            if 'ref' not in header:
                raise SourceError('leftovers.md "Waiting on others" table has no Ref column')
            waiting += [_clean(r['ref']) for r in rows if re.search(r'[A-Za-z0-9]', _clean(r['ref']))]
        elif h2 == 'Plan' and 'dates' in header:
            for r in rows:
                ds = DATE.findall(r['dates'])
                if len(ds) < 2:
                    raise SourceError(f'leftovers.md Plan row has no date range: {r["dates"]}')
                plan.append((ds[0], ds[1]))
    if not seen_stack:
        raise SourceError('leftovers.md has no table under "The stack"')
    if not seen_waiting:
        raise SourceError('leftovers.md has no "Waiting on others" table')
    keys = [r['key'] for r in stack]
    dup = sorted({k for k in keys if keys.count(k) > 1})
    if dup:
        raise SourceError('leftovers.md lists these IDs twice: ' + ', '.join(dup))
    return {'stack': stack, 'waiting': waiting, 'plan': plan}


def backlog_rows(left, plan):
    """The public deploymentBacklog rows: shape from leftovers.md, wording from status-plan.json."""
    words, owners = plan['backlog']['items'], plan['backlog']['owners']
    out, problems = [], []
    for r in left['stack']:
        w = words.get(r['key'])
        if w is None:
            problems.append(f'{r["key"]} has no public wording in {PLAN_SRC} backlog.items')
            continue
        if r['owner'] not in owners:
            problems.append(f'{r["key"]}: owner "{r["owner"]}" has no public name in {PLAN_SRC} backlog.owners')
            continue
        item, status = (w, None) if isinstance(w, str) else (w['item'], w.get('status'))
        out.append({'id': r['key'], 'item': item, 'size': r['size'], 'phase': r['phase'], 'owner': owners[r['owner']],
                    'status': status or ('Done' if r['status'].lower().startswith('done') else 'Open')})
    if problems:
        raise SourceError('; '.join(problems))
    return out


# ---- Maintenance and Fixes: the build components' open points move into the bucket --------------------------------

def _num(x):
    return int(x) if float(x).is_integer() else x


RAISED = re.compile(r'\bRaised\b[^|]{0,40}?(\d{4}-\d{2}-\d{2})')
_PM = _HUB = None  # the pmbook_points module and hub checkout, set by counted_components


def late_done(hub, files, since):
    """(points, [ids]) of the done, sized, non-engineering rows in files whose "Raised YYYY-MM-DD" is on or after
    since: work raised after the build, which counts in Maintenance and Fixes. Mirrors pmbook_points.count."""
    pm, rev, pts, ids, seen = _PM, MAIN, 0.0, [], set()
    for f in files:
        text = pm.git_show(hub, rev, f) or ''
        for section, header, cells in pm.rows(text):
            row = dict(zip(header, cells))
            rid = pm.clean(row.get('id', ''))
            if not re.search(r'[A-Za-z0-9]', rid) or (rid, f) in seen:
                continue
            seen.add((rid, f))
            if 'status' in header:
                st = pm.clean(row.get('status', '')).lower()
            elif section.lower().startswith('spike log'):
                rec = pm.clean(row.get('recommendation', '')).lower()
                st = 'open' if rec in ('', '-', '—') or rec.startswith('in progress') else 'done'
            else:
                continue
            size = pm.size_of(row.get('size', ''))
            if pm.EXCLUDED.match(st) or not pm.DONE.match(st) or size is None \
                    or any(pm.ENGINEERING in c.lower() for c in cells):
                continue
            m = RAISED.search(' | '.join(cells))
            if m and m.group(1) >= since:
                pts += size; ids.append(rid)
    return pts, ids


def held_open(hub, files):
    """[(id, status)] of the open rows in files whose status starts "Held": still to do, shown as held."""
    pm, out, seen = _PM, [], set()
    for f in files:
        text = pm.git_show(hub, MAIN, f) or ''
        for section, header, cells in pm.rows(text):
            if 'status' not in header:
                continue
            row = dict(zip(header, cells))
            rid = pm.clean(row.get('id', ''))
            st = pm.clean(row.get('status', ''))
            if rid and (rid, f) not in seen and st.lower().startswith('held'):
                seen.add((rid, f)); out.append((rid, st))
    return out


def fold(counted, plan):
    """({statusName: expected page figures}, [work-table rows]). Every component in plan.buildDoneOn keeps the done
    points of its build rows (raised before plan.buildCompletedOn); the done points of rows raised on or after it,
    and all its open points, items and unsized items, count in plan.maintenance.bucket, beside that component's
    own (docs/leftovers.md) rows, and each gets one work-table row under plan.maintenance.group."""
    mt = plan['maintenance']
    by = {name: r for name, _, r in counted}
    if mt['bucket'] not in by:
        raise SourceError(f'{mt["bucket"]!r} ({PLAN_SRC} maintenance.bucket) is not a counted component in .claude/hub.json')
    exp, rows = {}, []
    b = by[mt['bucket']]
    tot = {'done': b['done'], 'open': b['open'], 'items': b['items'], 'uns': [u.split(' ')[0] for u in b['unsizedOpen']]}
    for name, files, r in counted:
        if name == mt['bucket']:
            continue
        uns = [u.split(' ')[0] for u in r['unsizedOpen']]
        if name in plan['buildDoneOn']:
            late, _ = late_done(_HUB, files, plan['buildCompletedOn'])
            tot['done'] += late
            exp[name] = {'pointsDone': r['done'] - late, 'pointsRemaining': 0.0, 'pointsTotal': r['done'] - late,
                         'itemsRemaining': 0, 'itemsRemainingUnsized': []}
            tot['open'] += r['open']; tot['items'] += r['items']; tot['uns'] += uns
            if r['open'] or r['items'] or uns:
                n = r['items'] + len(uns)
                held = held_open(_HUB, files)
                status = f'Open, {n} item{"s" if n != 1 else ""}' + (f' ({len(uns)} not sized yet)' if uns else '')
                if held and len(held) == n:
                    status = '; '.join(f'{i} {s[0].lower() + s[1:]}' for i, s in held)
                elif held:
                    status += '; held: ' + ', '.join(i for i, _ in held)
                rows.append({'id': name, 'item': mt['item'].format(component=name), 'size': _num(r['open']),
                             'phase': mt['group'], 'owner': mt['owner'], 'status': status})
        else:
            exp[name] = {'pointsDone': r['done'], 'pointsRemaining': r['open'], 'pointsTotal': r['done'] + r['open'],
                         'itemsRemaining': r['items'], 'itemsRemainingUnsized': uns}
    exp[mt['bucket']] = {'pointsDone': tot['done'], 'pointsRemaining': tot['open'], 'pointsTotal': tot['done'] + tot['open'],
                         'itemsRemaining': tot['items'], 'itemsRemainingUnsized': tot['uns']}
    return exp, rows


def _add_wd(start, n):
    x = start
    while x.weekday() >= 5:
        x += dt.timedelta(1)
    k = 1
    while k < n:
        x += dt.timedelta(1)
        if x.weekday() < 5:
            k += 1
    return x


def reforecast(d):
    """The patcher's forecast (status_patch.py), again, on the folded figures."""
    import math
    f, comps = d['forecast'], {c['name']: c for c in d['components']}
    nxt = dt.date.fromisoformat(d['asOf']) + dt.timedelta(1)

    def when(rem, rate):
        return _add_wd(nxt, max(1, math.ceil(rem / rate))).isoformat() if rate > 0 else None
    for name, pc in f['perComponent'].items():
        if name not in comps:
            continue
        rem = comps[name]['pointsRemaining']
        a, b = max(pc['rateLast10'], pc['rateWhole']), min(pc['rateLast10'], pc['rateWhole'])
        pc['optimistic'], pc['likely'], pc['pessimistic'] = when(rem, a), when(rem, (a + b) / 2), when(rem, b)
    o = f['overall']
    o['pointsRemaining'] = sum(c['pointsRemaining'] for c in d['components'])
    o['itemsRemaining'] = sum(c['itemsRemaining'] for c in d['components'])
    for k in ('optimistic', 'likely', 'pessimistic'):
        known = [pc[k] for pc in f['perComponent'].values() if pc[k]]
        o[k] = max(known) if known else None


# ---- docs/hub/status-plan.json -----------------------------------------------------------------------------------

def parse_plan(text):
    try:
        p = json.loads(text)
    except ValueError as e:
        raise SourceError(f'{PLAN_SRC} is not valid JSON: {e}')
    for k in ('buildCompletedOn', 'buildDoneOn', 'maintenance', 'phases', 'milestones', 'backlog'):
        if k not in p:
            raise SourceError(f'{PLAN_SRC} has no {k}')
    for ph in p['phases']:
        for k in ('name', 'status', 'start', 'end'):
            if k not in ph:
                raise SourceError(f'{PLAN_SRC} phase {ph.get("name", "?")!r} has no {k}')
    for m in p['milestones']:
        if not m.get('name') or m.get('kind') not in ('actual', 'planned', 'forecast'):
            raise SourceError(f'{PLAN_SRC} milestone {m!r} needs a name and kind actual|planned|forecast')
        if not m.get('date') and not m.get('forecastOf'):
            raise SourceError(f'{PLAN_SRC} milestone {m["name"]!r} has no date')
    return p


# ---- deploy tags (uat-data.js) -----------------------------------------------------------------------------------

def deploy_tags(hub):
    def read(kind, fmt):
        out = []
        for line in git(hub, 'for-each-ref', f'refs/tags/deploy/{kind}', f'--format={fmt}').splitlines():
            name, _, sha = line.partition('|')
            m = re.fullmatch(rf'deploy/{kind}/(?P<part>.+)-(?P<d>\d{{8}})-(?P<t>\d{{6}})', name)
            if not m:
                continue
            at = dt.datetime.strptime(m['d'] + m['t'], '%Y%m%d%H%M%S').isoformat()
            out.append({'part': m['part'], 'at': at, **({'commit': sha} if kind == 'uat' else
                                                         {'version': f"{m['d']}-{m['t']}"})})
        return sorted(out, key=lambda x: (x['at'], x['part']), reverse=True)
    return read('uat', '%(refname:short)|%(objectname:short=8)'), read('prod', '%(refname:short)')


# ---- generated .js files -----------------------------------------------------------------------------------------

def queue_js(md, stamp):
    return ('// Generated by scripts/publish-status.py from queue.md. Do not edit by hand.\n'
            f'window.QUEUE_PUBLISHED = {json.dumps(stamp)};\n'
            f'window.QUEUE_MD = {json.dumps(md, ensure_ascii=False)};\n')


def uat_js(data):
    return ('// Generated by scripts/publish-status.py from the deploy tags, uat-notes.json and uat-status.json. '
            'Do not edit by hand.\n'
            f'window.UAT_DATA = {json.dumps(data, ensure_ascii=False, separators=(",", ":"))};\n')


def read_js_value(text, name):
    m = re.search(rf'^window\.{re.escape(name)} = (.*);$', text, re.M)
    if not m:
        raise SourceError(f'window.{name} not found')
    return json.loads(m.group(1))


def dump_json(obj, indent):
    return json.dumps(obj, indent=indent, ensure_ascii=False) + '\n'
