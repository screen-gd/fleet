# Skill merges, October 28, 2026

Screen chose these changes from the [skill overlaps](2026-10-28-skill-overlaps.html) review. Fleet now manages 100 skills. Skills outside these five decisions were not changed, apart from renamed references.

## Removed

`brutalist-skill`, `soft-skill` and `stitch-skill`. Their names are in `excludedNames`, so the installer retires their discovery links. `minimalist-skill` stays.

## Merged

| New skill | Built from | Notes |
| --- | --- | --- |
| `motion` | Emil Kowalski's `emil-design-eng` (base), LottieFiles' `motion-design` | Emil's rules decide UI motion. Screen's no-continuous-animation and no-blur rules come first. `animate-skill` has no license, so it is linked as a source and none of its text is copied. Both MIT licenses sit in the skill folder. |
| `pr` | Matt's `pr` (base), tstack's `file-pr` | The template and filing steps run together. A repository's own PR template takes precedence. |
| `bro` | `bro` (base), Matt's `wait-what` | Restates the last message plainly, using `CONTEXT.md` terms when present. |
| `explain` | pstack `how` (base) and `why` | One read-only skill for how code works and why it is shaped that way. Both reference sets are kept. |

Each merged registry entry keeps its base `upstreamReference` for the update checker and lists the other sources in `mergedFrom`. `research`, `full-send`, `full-stop` and the CSS and animation library skills are unchanged.

## Renamed references

`full-send` and `takeover` now point to `pr`. `ask-matt`, `blast-radius` and `poteto-mode` now point to `explain`; `poteto-mode` maps its upstream playbooks' `how` and `why` to `explain`. `motion-catalogue` lists `motion` in place of the three former entries. Their fingerprints were refreshed.

## Preservation and checks

Every changed or removed skill, the registry, README and runtime guide were copied first to the machine-local backup `C:/Users/Administrator/.agents/skill-backups/Fleet/20261028-052639-merge-round1`. Backup fingerprints matched the folders before deletion. Upstream sources for the motion merge were fetched read-only into `.agents/fleet/upstream-cache/merge-round1`.
