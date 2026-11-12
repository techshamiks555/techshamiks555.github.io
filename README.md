# Portfolio site (source)

Status: **Design (not built)** for all five projects, as of 12 November 2026.

This repository is the private source of the portfolio site. It holds the content, the generator, the checks and the history. Only the generated pages are meant to be public.

AI agents wrote this site's code and text under the owner's direction and review.

## Layout

| Path | What it is | Public? |
| --- | --- | --- |
| `index.html`, `projects/`, `changelog/`, `assets/` | The generated pages and their stylesheet | Yes |
| `content.py` | Every word and every external link on the site | No |
| `build.py` | Generates the pages from `content.py` | No |
| `check.py` | Publishing checks | No |
| `.github/workflows/check.yml` | Runs the build and the checks on each push | No |

The five projects, in build order: Context P&L, Judge Health Check, Preference Dataset Linter, Legacy Integration Sandbox, Agent Trace Triage.

## Change something

Edit `content.py`, then:

```bash
python3 build.py                  # regenerate the pages
python3 check.py                  # run the publishing checks
python3 build.py --export _site   # copy only the public files to _site/
```

All scripts use the Python standard library only. Commit `content.py` together with the regenerated pages; the CI workflow fails if they differ.

## Publish

The public site lives in a separate public repository that contains nothing but the files from `_site/`.

1. Run `python3 build.py --export _site`.
2. Put the contents of `_site/` at the root of the public repository, replacing what is there.
3. In that repository: Settings, then Pages, then "Deploy from a branch", branch `main`, folder `/ (root)`.

A repository named exactly `<username>.github.io` is served at `https://<username>.github.io/`. Any other name is served at `https://<username>.github.io/<repository-name>/`. All links in the site are relative, so both work.

## Things the owner fills in at the top of `content.py`

- `display_name` (the GitHub handle is shown until then)
- `email`, `linkedin_url`, `resume_path`
- `base_url`, once the Pages address is final
- `repo_url` on each project, once its public repository exists
- `ai_note`, if the authorship wording should read differently

## Rules the site follows

- Three status labels only: **Runnable**, **Demo on bundled data**, **Design (not built)**. A project keeps the label its repository has earned today.
- No number is shown as a result unless a ledger row backs it: raw result file, run date, model snapshot and interval.
- An external link goes into `content.py` only after the page was opened. Each entry was opened on the date recorded in `OPENED`.
- A block that does not exist yet (demo, evidence ledger, repository link) is left out, not mocked.
- The walkthrough on each project page animates the design diagram. It is labelled as a design and is not a recording of a run.
- An error found after publishing is fixed the same day and logged in the changelog.

## What `check.py` verifies

- Every internal link and anchor resolves.
- Every external link is in the verified list or is one of the owner's project repositories.
- Each page has one `h1`, a language, a viewport, the AI-authorship note and a last-updated date.
- No scripts, iframes or forms.
- A design page says "No measured result yet" and "Not runnable yet" and shows no demo or ledger block.
- "How it works" prose stays within 150 words; each page lists three to five skills.
- Plain punctuation everywhere: no long dashes, curly quotes, ellipsis characters, arrows or emoji.
- No tool boilerplate in the public pages.
- Text and meaningful borders meet WCAG AA contrast in the light and dark schemes.

## Licences

- Font: Public Sans, under the SIL Open Font License 1.1. See `assets/fonts/OFL.txt`.
- Project repositories linked from the site: AGPL-3.0.
