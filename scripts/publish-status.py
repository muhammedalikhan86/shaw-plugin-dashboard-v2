"""Rebuild every section of the status site from its source in one pass, check it, and commit it.

usage:
    python -I scripts/publish-status.py "<log line in plain words>" [--rebase] [--dry-run] [--no-commit]
                                        [--hub <hub checkout>] [--patcher-dir <dir>] [--trailer "<line>" ...]

One clock read gives the run's stamp; status.json (updatedAt, asOf, the new log entry), uat-data.js (generated),
queue-data.js (QUEUE_PUBLISHED), uat-notes.json and uat-status.json (published) all carry it, and the three pages
show it. What comes from where:

  counts, velocity, forecast   the hub skill's status_patch.py, counted from the PMBooks on main (--rebase passes on)
  phases, milestones,          docs/hub/status-plan.json on main (the one hand-kept source of dates)
  buildCompletedOn, buildDoneOn
  pathway, goLive              status-plan.json: the stack groups the page shows as Pathway to Production and
                               Production/Go-Live, each in its own section
  deploymentBacklog            docs/leftovers.md on main ("The stack"), public wording from status-plan.json, plus one
                               row per build component holding its open points (status-plan.json maintenance)
  Maintenance and Fixes        the bucket's own rows (leftovers.md) plus every open point on the components in
                               status-plan.json buildDoneOn (everything raised after the build); they show 0 left
  waitingOnOthers              docs/leftovers.md on main ("Waiting on others"): the count, and the refs
  queue.md, queue-data.js      the hub's .claude/queue.md, byte for byte
  uat-data.js                  the hub's deploy tags, uat-notes.json, uat-status.json

The hub's queue, leftovers and plan must be committed first. If any source fails to parse, or the guard
(check-status.py) fails on the rebuilt files, nothing is written. The guard runs again last, on the written
files, and the commit (by path: the data files and the three pages) is refused if it fails. Never pushes.
--dry-run builds and checks, and writes nothing.
"""
import argparse
import json
import os
import shutil
import subprocess
import sys
import tempfile

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import status_common as sc  # noqa: E402

HOOK_SRC = os.path.join(sc.SITE, 'scripts', 'pre-commit')


def build(args, stamp, tmp):
    hub = args.hub
    day = stamp[:10]
    for p in (sc.QUEUE_SRC, sc.LEFTOVERS_SRC, sc.PLAN_SRC):
        if sc.dirty(hub, p):
            raise sc.SourceError(f'{p} has uncommitted changes in the hub checkout; commit it first')
    with open(os.path.join(hub, sc.QUEUE_SRC), 'rb') as f:
        queue = f.read()
    queue_text = queue.decode('utf-8')
    left = sc.parse_leftovers(sc.git_show(hub, sc.LEFTOVERS_SRC))
    plan = sc.parse_plan(sc.git_show(hub, sc.PLAN_SRC))
    backlog = sc.backlog_rows(left, plan)
    notes, status = ({k: v for k, v in json.load(open(os.path.join(sc.SITE, n), encoding='utf-8')).items()
                      if k != 'published'} for n in ('uat-notes.json', 'uat-status.json'))
    deploys, prod = sc.deploy_tags(hub)
    scripts = sc.skill_scripts(args.patcher_dir)
    pm = sc.pmbook_module(scripts)
    _, counted = sc.counted_components(hub, pm)

    # Counts, velocity and forecast: the hub skill's patcher, on a copy.
    work = os.path.join(tmp, 'status.json')
    shutil.copyfile(os.path.join(sc.SITE, 'status.json'), work)
    # The page holds folded figures; the patcher compares them with raw PMBook counts, so its per-component
    # done deltas (and the rateWhole it moves with them) are wrong once folded. Keep the page's own, and move
    # rateWhole below by the folded deltas instead. The overall rate and the series use the sum, which is right.
    before = json.load(open(work, encoding='utf-8'))
    old_done = {c['name']: c['pointsDone'] for c in before['components']}
    old_rate = {n: pc['rateWhole'] for n, pc in before['forecast']['perComponent'].items()}
    cmd = [sys.executable, '-I', os.path.join(scripts, 'status_patch.py'), '--hub', hub, day, args.note, '--status', work]
    if args.rebase:
        cmd.append('--rebase')
    r = subprocess.run(cmd, capture_output=True, text=True, encoding='utf-8', errors='replace')
    # Its "done points fell" note compares raw counts with folded figures; the folded check is printed below.
    sys.stdout.write(''.join(ln for ln in r.stdout.splitlines(True)
                             if 'NOTE: done points fell' not in ln))
    sys.stdout.flush()
    if r.returncode != 0:
        raise sc.SourceError(f'status_patch.py failed: {(r.stderr or r.stdout).strip()}')
    d = json.load(open(work, encoding='utf-8'))

    d['asOf'] = day
    d['updatedAt'] = stamp
    d['log'][-1]['at'] = stamp
    d['buildCompletedOn'] = plan['buildCompletedOn']
    d['phases'] = plan['phases']
    # Maintenance and Fixes: the build components' open points (everything raised after the build) count there.
    expected, fix_rows = sc.fold(counted, plan)
    for c in d['components']:
        c.update(expected.get(c['name'], {}))
        if c['name'] in plan['buildDoneOn']:
            c['buildDoneOn'] = plan['buildDoneOn'][c['name']]
        else:
            c.pop('buildDoneOn', None)
    nw = d['velocity']['wholePeriodWorkingDays']
    for c in d['components']:
        n = c['name']
        if n not in old_done or n not in d['forecast']['perComponent']:
            continue
        dd = c['pointsDone'] - old_done[n]
        if dd < 0 and not args.rebase:
            print(f'  NOTE: {n} done points fell ({dd:+g}, folded); a row was tagged [engineering] or reopened. '
                  'If it was a tag, publish with --rebase.')
        d['forecast']['perComponent'][n]['rateWhole'] = (old_rate[n] if args.rebase
                                                         else round(old_rate[n] + dd / nw, 2))
    sc.reforecast(d)
    per = d['forecast']['perComponent']
    ms = []
    for m in plan['milestones']:
        m = dict(m)
        if m.get('forecastOf'):
            if m['forecastOf'] not in per:
                raise sc.SourceError(f'milestone {m["name"]!r}: forecastOf {m["forecastOf"]!r} is not a component')
            m['date'] = per[m['forecastOf']]['likely']
        ms.append(m)
    d['milestones'] = ms
    d['deploymentBacklog'] = fix_rows + backlog
    # Pathway to Production and Production/Go-Live: leftovers.md stack groups the page shows in their own sections
    # (status-plan.json pathway and goLive).
    for key in ('pathway', 'goLive'):
        if plan.get(key):
            d[key] = {k: v for k, v in plan[key].items() if not k.startswith('_')}
        else:
            d.pop(key, None)
    d['waitingOnOthers'] = len(left['waiting'])
    d['waitingOnOthersRefs'] = left['waiting']
    src = {'number': 'phases, milestones and the work table wording', 'file': sc.PLAN_SRC}
    if src not in d.get('sources', []):
        d.setdefault('sources', []).append(src)

    notes_out = {'published': stamp, **notes}
    status_out = {'published': stamp, **status}
    return {
        'status.json': sc.dump_json(d, 1).encode('utf-8'),
        'queue.md': queue,
        'queue-data.js': sc.queue_js(queue_text, stamp).encode('utf-8'),
        'uat-notes.json': sc.dump_json(notes_out, 2).encode('utf-8'),
        'uat-status.json': sc.dump_json(status_out, 2).encode('utf-8'),
        'uat-data.js': sc.uat_js({'generated': stamp, 'deploys': deploys, 'notes': notes_out, 'status': status_out,
                                  'prod': {'deploys': prod}}).encode('utf-8'),
    }


def write_all(files, folder):
    for name, data in files.items():
        path = os.path.join(folder, name)
        with open(path + '.new', 'wb') as f:
            f.write(data)
    for name in files:
        path = os.path.join(folder, name)
        os.replace(path + '.new', path)


def guard(hub, patcher_dir, data_dir=None):
    cmd = [sys.executable, '-I', os.path.join(sc.SITE, 'scripts', 'check-status.py'), '--hub', hub]
    if patcher_dir:
        cmd += ['--patcher-dir', patcher_dir]
    if data_dir:
        cmd += ['--data-dir', data_dir]
    return subprocess.run(cmd).returncode == 0


def install_hook():
    dest = os.path.join(sc.SITE, '.git', 'hooks', 'pre-commit')
    new = open(HOOK_SRC, 'rb').read().replace(b'\r\n', b'\n')  # a CRLF checkout would break the shebang
    if not os.path.isfile(dest) or open(dest, 'rb').read() != new:
        with open(dest, 'wb') as f:
            f.write(new)
        print('pre-commit hook installed')


def main():
    ap = argparse.ArgumentParser(description=__doc__.split('\n')[0])
    ap.add_argument('note')
    ap.add_argument('--hub', default=sc.DEFAULT_HUB)
    ap.add_argument('--patcher-dir')
    ap.add_argument('--rebase', action='store_true')
    ap.add_argument('--dry-run', action='store_true')
    ap.add_argument('--no-commit', action='store_true')
    ap.add_argument('--trailer', action='append', default=[])
    args = ap.parse_args()
    args.hub = os.path.abspath(args.hub)

    stamp = sc.now_stamp()
    tmp = tempfile.mkdtemp(prefix='publish-status-')
    try:
        try:
            files = build(args, stamp, tmp)
        except (sc.SourceError, OSError, ValueError, KeyError) as e:
            print(f'NOT PUBLISHED: {e}', file=sys.stderr)
            return 1
        stage = os.path.join(tmp, 'site')
        os.makedirs(stage)
        write_all(files, stage)
        if not guard(args.hub, args.patcher_dir, stage):
            print('NOT PUBLISHED: the guard failed on the rebuilt files; nothing was written', file=sys.stderr)
            return 1
        if args.dry_run:
            print(f'dry run: every section rebuilt and checked at {stamp}; nothing written')
            return 0
        write_all(files, sc.SITE)
        install_hook()
        print(f'written at {stamp}: ' + ', '.join(files))
        if not guard(args.hub, args.patcher_dir):
            print('NOT COMMITTED: the guard failed on the written files', file=sys.stderr)
            return 1
        if args.no_commit:
            return 0
        msg = f'status: {args.note}' + ('\n\n' + '\n'.join(args.trailer) if args.trailer else '')
        r = subprocess.run(['git', '-C', sc.SITE, 'commit', '-q', '-m', msg, '--', *sc.DATA_FILES, *sc.PAGES])
        if r.returncode != 0:
            print('NOT COMMITTED: git commit failed', file=sys.stderr)
            return 1
        print(sc.git(sc.SITE, 'log', '-1', '--format=committed %h %s').strip() + ' (not pushed)')
        return 0
    finally:
        shutil.rmtree(tmp, ignore_errors=True)


if __name__ == '__main__':
    sys.exit(main())
