"""The status site's guard: exits 1, with one plain line per problem, when any page or data file is stale or
contradicts itself. Runs as the last step of publish-status.py and as this repo's pre-commit hook.

usage:
    python -I scripts/check-status.py [--hub <hub checkout>] [--patcher-dir <dir>] [--data-dir <folder>]

It fails on:
  1. stamps that differ: status.json updatedAt, asOf and its newest log entry, uat-data.js generated,
     queue-data.js QUEUE_PUBLISHED, uat-notes.json and uat-status.json published; a page that does not show
     that stamp with the shared formatter;
  2. a section older than its source: a source committed (or edited and not committed) after the stamp; counts
     that differ from the PMBooks on main; queue.md not byte-identical to the hub's .claude/queue.md; queue-data.js,
     uat-data.js not matching queue.md, uat-notes.json, uat-status.json and the deploy tags; phases, milestones,
     build dates or the work table not matching docs/hub/status-plan.json and docs/leftovers.md;
  3. contradictions: a forecast or planned milestone dated in the past, an actual one in the future, a forecast
     milestone whose component still has points left on a past date, duplicate or conflicting milestone names;
     a phase Done with open points under it (Build: every component in buildDoneOn) or a future end, In progress outside its dates, Planned after its start;
  4. a work-table or waiting row not in docs/leftovers.md, or a leftovers row missing from the page.
--data-dir checks data files in another folder (publish-status.py checks its rebuild there before writing).
"""
import argparse
import datetime as dt
import json
import os
import re
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import status_common as sc  # noqa: E402

P = []


def bad(msg):
    P.append(msg)


def load(folder):
    out = {}
    for n in sc.DATA_FILES:
        path = os.path.join(folder, n)
        try:
            raw = open(path, 'rb').read()
        except OSError:
            bad(f'{n} is missing')
            continue
        try:
            if n.endswith('.json'):
                out[n] = json.loads(raw.decode('utf-8'))
            elif n == 'queue-data.js':
                txt = raw.decode('utf-8')
                out[n] = {'published': sc.read_js_value(txt, 'QUEUE_PUBLISHED'), 'md': sc.read_js_value(txt, 'QUEUE_MD')}
            elif n == 'uat-data.js':
                out[n] = sc.read_js_value(raw.decode('utf-8'), 'UAT_DATA')
            else:
                out[n] = raw
        except (ValueError, sc.SourceError) as e:
            bad(f'{n} does not parse: {e}')
    return out


def norm(name):
    return re.sub(r'\s+', ' ', re.sub(r'\([^)]*\)', '', name)).strip().lower()


def check_stamps(D, S):
    st = D.get('status.json', {})
    if st.get('asOf') != S[:10]:
        bad(f'status.json asOf is {st.get("asOf")}, its updatedAt is {S}')
    log = st.get('log') or [{}]
    if log[-1].get('at') != S:
        bad(f'status.json newest log entry is stamped {log[-1].get("at")}, its updatedAt is {S}')
    pairs = [('uat-data.js generated', D.get('uat-data.js', {}).get('generated')),
             ('uat-data.js notes.published', (D.get('uat-data.js', {}).get('notes') or {}).get('published')),
             ('uat-data.js status.published', (D.get('uat-data.js', {}).get('status') or {}).get('published')),
             ('queue-data.js QUEUE_PUBLISHED', D.get('queue-data.js', {}).get('published')),
             ('uat-notes.json published', D.get('uat-notes.json', {}).get('published')),
             ('uat-status.json published', D.get('uat-status.json', {}).get('published'))]
    for what, v in pairs:
        if v != S:
            bad(f'{what} is {v}, status.json updatedAt is {S}')
    for page in sc.PAGES:
        try:
            html = open(os.path.join(sc.SITE, page), encoding='utf-8').read()
        except OSError:
            bad(f'{page} is missing')
            continue
        if sc.STAMP_FN not in html:
            bad(f'{page} does not carry the shared stamp formatter')
        if sc.PAGE_STAMP_CALL[page] not in html:
            bad(f'{page} does not show the run stamp ({sc.PAGE_STAMP_CALL[page]})')


def check_copies(D, hub):
    try:
        src = open(os.path.join(hub, sc.QUEUE_SRC), 'rb').read()
        if D.get('queue.md') is not None and D['queue.md'] != src:
            bad(f'queue.md is not byte-identical to the hub\'s {sc.QUEUE_SRC}')
    except OSError:
        bad(f'the hub\'s {sc.QUEUE_SRC} is missing')
    q = D.get('queue-data.js')
    if q and D.get('queue.md') is not None and q['md'] != D['queue.md'].decode('utf-8', 'replace'):
        bad('queue-data.js does not hold queue.md as it is')
    u = D.get('uat-data.js')
    if u:
        if 'uat-notes.json' in D and u.get('notes') != D['uat-notes.json']:
            bad('uat-data.js notes differ from uat-notes.json')
        if 'uat-status.json' in D and u.get('status') != D['uat-status.json']:
            bad('uat-data.js status differs from uat-status.json')
        try:
            deploys, prod = sc.deploy_tags(hub)
            if u.get('deploys') != deploys:
                bad('uat-data.js test-site deploy log differs from the hub\'s deploy/uat tags')
            if (u.get('prod') or {}).get('deploys') != prod:
                bad('uat-data.js live deploy log differs from the hub\'s deploy/prod tags')
        except sc.SourceError as e:
            bad(str(e))


def check_sources(hub, S, counted):
    stamp = sc.parse_time(S)
    groups = [(p, [p]) for p in (sc.QUEUE_SRC, sc.LEFTOVERS_SRC, sc.PLAN_SRC)]
    groups += [(f'{name} PMBooks', files) for name, files, _ in counted]
    for label, paths in groups:
        t = sc.last_commit(hub, paths)
        if t and t > stamp:
            bad(f'{label} was committed {t.isoformat()}, after the stamp {S}; publish again')
    for p in (sc.QUEUE_SRC, sc.LEFTOVERS_SRC, sc.PLAN_SRC):
        full = os.path.join(hub, p)
        if sc.dirty(hub, p) and os.path.exists(full) and \
                dt.datetime.fromtimestamp(os.path.getmtime(full)).astimezone() > stamp:
            bad(f'{p} was edited after the stamp {S} and is not committed; commit it and publish again')


def check_counts(st, counted, plan):
    """Page figures against the PMBooks on main, with the build components' open points folded into
    Maintenance and Fixes (status_common.fold)."""
    page = {c['name']: c for c in st.get('components', [])}
    try:
        exp, _ = sc.fold(counted, plan)
    except sc.SourceError as e:
        bad(str(e))
        return
    for name, want in exp.items():
        c = page.get(name)
        if c is None:
            bad(f'status.json has no component {name!r}')
            continue
        for k, v in want.items():
            if c.get(k) != v:
                bad(f'{name} {k} is {c.get(k)} on the page, {v} from the PMBooks on main')


def check_plan(st, plan):
    if st.get('phases') != plan['phases']:
        bad(f'status.json phases differ from {sc.PLAN_SRC}')
    per = st.get('forecast', {}).get('perComponent', {})
    want = [dict(m, date=per.get(m['forecastOf'], {}).get('likely')) if m.get('forecastOf') else m
            for m in plan['milestones']]
    if st.get('milestones') != want:
        bad(f'status.json milestones differ from {sc.PLAN_SRC}')
    if st.get('buildCompletedOn') != plan['buildCompletedOn']:
        bad(f'status.json buildCompletedOn is {st.get("buildCompletedOn")}, {sc.PLAN_SRC} says {plan["buildCompletedOn"]}')
    for c in st.get('components', []):
        if c.get('buildDoneOn') != plan['buildDoneOn'].get(c['name']):
            bad(f'{c["name"]} buildDoneOn is {c.get("buildDoneOn")}, {sc.PLAN_SRC} says {plan["buildDoneOn"].get(c["name"])}')


def check_backlog(st, left, plan, counted):
    try:
        want = sc.fold(counted, plan)[1] + sc.backlog_rows(left, plan)
    except sc.SourceError as e:
        bad(str(e))
        return
    have = st.get('deploymentBacklog', [])
    hk = {r.get('id'): r for r in have}
    wk = {r['id']: r for r in want}
    for r in have:
        if r.get('id') not in wk:
            bad(f'work-table row {r.get("id") or "(no id)"} "{r.get("item", "")[:50]}" is not in docs/leftovers.md or the build components\' open points')
    for i, r in wk.items():
        if i not in hk:
            bad(f'docs/leftovers.md row {i} is missing from the work table')
        elif hk[i] != r:
            diff = [k for k in r if hk[i].get(k) != r[k]]
            bad(f'work-table row {i} differs from docs/leftovers.md / {sc.PLAN_SRC} in: {", ".join(diff)}')
    if [r.get('id') for r in have if r.get('id') in wk] != [r['id'] for r in want if r['id'] in hk]:
        bad('work-table rows are not in docs/leftovers.md order')
    refs = st.get('waitingOnOthersRefs')
    if not isinstance(refs, list):
        bad('status.json has no waitingOnOthersRefs list')
        refs = []
    for x in refs:
        if x not in left['waiting']:
            bad(f'waiting row {x} is not in docs/leftovers.md "Waiting on others"')
    for x in left['waiting']:
        if x not in refs:
            bad(f'docs/leftovers.md waiting row {x} is missing from status.json')
    if st.get('waitingOnOthers') != len(left['waiting']):
        bad(f'waitingOnOthers is {st.get("waitingOnOthers")}, docs/leftovers.md lists {len(left["waiting"])}')


def check_contradictions(st, left, plan, today):
    comps = {c['name']: c for c in st.get('components', [])}
    ms = st.get('milestones', [])
    phases = st.get('phases', [])
    seen = {}
    for m in ms:
        n = norm(m['name'])
        if n in seen:
            bad(f'milestone "{m["name"]}" duplicates "{seen[n]}"')
        seen[n] = m['name']
        date, kind = m.get('date'), m.get('kind')
        if not date:
            bad(f'milestone "{m["name"]}" has no date')
            continue
        if kind in ('forecast', 'planned') and date < today:
            bad(f'milestone "{m["name"]}" is dated {date}, in the past, and is still {kind}')
        if kind == 'actual' and date > today:
            bad(f'milestone "{m["name"]}" is actual but dated {date}, in the future')
        if kind == 'forecast':
            for cn, c in comps.items():
                tied = m.get('forecastOf') == cn or norm(m['name']).startswith(cn.lower() + ' ')
                if tied and date < today and c.get('pointsRemaining', 0) > 0:
                    bad(f'milestone "{m["name"]}" is dated {date}, in the past, while {cn} has '
                        f'{c["pointsRemaining"]:g} points left')
                if tied and 'build complete' in norm(m['name']) and c.get('buildDoneOn'):
                    bad(f'milestone "{m["name"]}" forecasts a build {cn} finished on {c["buildDoneOn"]}')
    actual = [m for m in ms if m.get('kind') == 'actual']
    for a in actual:
        na = norm(a['name'])
        for b in ms:
            if b is a or b.get('kind') == 'actual':
                continue
            nb = norm(b['name'])
            if nb == na or nb.endswith(' ' + na) or na.endswith(' ' + nb):
                bad(f'milestones conflict: "{a["name"]}" (actual, {a["date"]}) and "{b["name"]}" ({b.get("kind")}, {b.get("date")})')
    for m in ms:
        w = norm(m['name']).split()[:2]
        for p in phases:
            if m.get('date') in (p.get('start'), p.get('end')) and len(w) == 2 and norm(p['name']).split()[:2] == w:
                bad(f'milestone "{m["name"]}" duplicates phase "{p["name"]}" ({m["date"]})')
    for i, p in enumerate(phases):
        name, s, e, status = p['name'], p.get('start'), p.get('end'), (p.get('status') or '').lower()
        if s and e and s > e:
            bad(f'phase "{name}" starts {s}, after it ends {e}')
        if status.startswith('done'):
            if e and e > today:
                bad(f'phase "{name}" is Done but ends {e}, in the future')
            for w in p.get('work', []):
                if w.startswith('leftovers:'):
                    g = w.split(':', 1)[1]
                    op = [r for r in left['stack'] if r['phase'] == g and not r['status'].lower().startswith('done')]
                    if op:
                        bad(f'phase "{name}" is Done while docs/leftovers.md "{g}" has open rows: '
                            + ', '.join(r['key'] for r in op))
                elif comps.get(w, {}).get('pointsRemaining', 0) > 0:
                    bad(f'phase "{name}" is Done while {w} has {comps[w]["pointsRemaining"]:g} points left')
            if i == 0 and e != st.get('buildCompletedOn'):
                bad(f'phase "{name}" ends {e}, buildCompletedOn is {st.get("buildCompletedOn")}')
        elif 'progress' in status:
            if s and s > today:
                bad(f'phase "{name}" is In progress but starts {s}, in the future')
            if e and e < today:
                bad(f'phase "{name}" is In progress but ended {e}')
        elif status.startswith('planned') and s and s < today:
            bad(f'phase "{name}" is still Planned but started {s}')
    # Per-component build finish dates: later than buildCompletedOn is fine (items done after that day); before the
    # Build phase started, or in the future, is not.
    bstart = phases[0].get('start') if phases else None
    for cn, c in comps.items():
        bd = c.get('buildDoneOn')
        if bd and bstart and bd < bstart:
            bad(f'{cn} build finished {bd}, before the Build phase started {bstart}')
        if bd and bd > today:
            bad(f'{cn} build finish {bd} is in the future')
    if phases and (phases[0].get('status') or '').lower().startswith('done'):
        for cn in plan['buildDoneOn']:
            if cn not in comps:
                bad(f'{sc.PLAN_SRC} buildDoneOn names {cn!r}, not a component on the page')
            elif comps[cn].get('pointsRemaining', 0) > 0 and cn not in phases[0].get('work', []):
                bad(f'phase "{phases[0]["name"]}" is Done while {cn} has {comps[cn]["pointsRemaining"]:g} points left')
    ranges = {(p.get('start'), p.get('end')) for p in phases}
    for s, e in left['plan']:
        if (s, e) not in ranges:
            bad(f'docs/leftovers.md Plan has {s} to {e}; no phase in {sc.PLAN_SRC} has those dates')


def main():
    ap = argparse.ArgumentParser(description=__doc__.split('\n')[0])
    ap.add_argument('--hub', default=sc.DEFAULT_HUB)
    ap.add_argument('--patcher-dir')
    ap.add_argument('--data-dir', default=sc.SITE)
    args = ap.parse_args()
    hub = os.path.abspath(args.hub)

    D = load(args.data_dir)
    st = D.get('status.json')
    S = (st or {}).get('updatedAt')
    if not S:
        bad('status.json has no updatedAt')
    else:
        check_stamps(D, S)
        check_copies(D, hub)
        try:
            left = sc.parse_leftovers(sc.git_show(hub, sc.LEFTOVERS_SRC))
            plan = sc.parse_plan(sc.git_show(hub, sc.PLAN_SRC))
            pm = sc.pmbook_module(sc.skill_scripts(args.patcher_dir))
            _, counted = sc.counted_components(hub, pm)
        except sc.SourceError as e:
            bad(f'a source does not parse: {e}')
        else:
            check_sources(hub, S, counted)
            check_counts(st, counted, plan)
            check_plan(st, plan)
            check_backlog(st, left, plan, counted)
            check_contradictions(st, left, plan, S[:10])
    if P:
        for p in P:
            print(f'STALE: {p}')
        print(f'check-status: {len(P)} problem(s); run scripts/publish-status.py after fixing the source')
        return 1
    print(f'check-status: OK, every page and data file at {S}')
    return 0


if __name__ == '__main__':
    sys.exit(main())
