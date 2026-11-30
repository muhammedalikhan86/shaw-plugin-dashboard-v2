# Shaw Portal status site

Static pages served by Vercel: `index.html` (test site and live deploy log), `status.html` (project status) and
`queue.html` (worker queue). Their data files are `status.json`, `uat-data.js`, `uat-notes.json`,
`uat-status.json`, `queue.md` and `queue-data.js`.

## Publishing the status

Never edit a data file by hand. Change the source in the hub checkout (`shaw-plugin-dashboard`), commit it there,
then rebuild everything in one run:

```
python -I scripts/publish-status.py "<what changed, in plain words>"
```

| Section | Source (hub checkout) |
| --- | --- |
| Points, velocity, forecast | component PMBooks on `main`, via the hub skill's `status_patch.py` (`--rebase` passes on) |
| Phases, milestones, build dates, work-table wording | `docs/hub/status-plan.json` |
| Work table and waiting count | `docs/leftovers.md` (*The stack*, *Waiting on others*) |
| Maintenance and Fixes | leftovers.md's rows plus every open point on the build components (`status-plan.json` `buildDoneOn`): everything raised after the build, one work-table row per component |
| Queue page | `.claude/queue.md`, copied byte for byte |
| Deploy log | `deploy/uat/*` and `deploy/prod/*` tags, plus `uat-notes.json` and `uat-status.json` here |

One clock read gives the run's stamp; every data file carries it and every page shows it. If a source does not
parse, or the guard fails, nothing is written or committed. The run commits the data files and the three pages
by path, and never pushes. `--dry-run` checks without writing; `--no-commit` writes without committing.

After a test-site release, add its row to `uat-notes.json` (or run `update-uat-status.ps1`), then publish. The old
`update-uat-data.ps1` and `update-queue-data.ps1` write their own stamps, so the guard rejects their output.

## The guard

`scripts/check-status.py` exits non-zero, one `STALE:` line per problem, when stamps differ across files or pages,
a source was committed after the stamp, counts or rows differ from their source, or dates contradict each other
(a past forecast, a Done phase with open work, duplicate milestones).

It runs as a pre-commit hook on any commit that touches a status page or data file, so a hand edit cannot be
committed stale. `publish-status.py` installs the hook; to install it by hand:

```
cp scripts/pre-commit .git/hooks/pre-commit
```
