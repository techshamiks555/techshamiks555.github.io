# Shamik Santra · Portfolio

Status as of 2 December 2026: Voice-to-eMDR is **Demo on bundled data**; of its six modules, three are **Runnable** and three **Demo on bundled data**.

This repository holds a static site: a home page built from the owner's CV, in the order about, skills, projects, experience and education, contact; and pages for Voice-to-eMDR and its six modules, imported from that repository's site export. The look follows a warm editorial portfolio style: off-white canvas, heavy Inter headings, a cyan accent and a mustard highlighter, with light and dark themes that follow the system setting. It shows each module at its true status, and every number cites a ledger row in that repository.

AI agents wrote this site's code and text under the owner's direction and review.

## What is here

| Path | What it is |
| --- | --- |
| `index.html` | Home: hero, about, skills, projects (Voice-to-eMDR, its six modules and five capabilities inside them), experience and education, contact |
| `projects/voice-to-emdr/` | Voice-to-eMDR and one page per module, rendered from `imports/voice-to-emdr/` |
| `imports/voice-to-emdr/` | The Voice-to-eMDR site export and Workbench video, copied unchanged (see its `SOURCE.md`; AGPL-3.0-or-later) |
| `assets/site.css` | The only stylesheet. No JavaScript, no trackers, no forms |
| `assets/fonts/` | Inter (variable, latin), self-hosted, with its SIL Open Font License |
| `assets/resume.pdf` | The CV, with phone number and email removed |
| `content.py` | Every word and every external link on the site, including the CV content (`CV`) |
| `build.py` | Generates the pages from `content.py` and `imports/` |
| `check.py` | Publishing checks |

The six Voice-to-eMDR modules: Ontology Studio, Fine-Tune and Eval, Agent Harness, Enterprise Sandbox, Voice Intake, Release Gate.

Five capabilities inside them, listed in `V2E["highlights"]` in `content.py`: legacy integration sandbox (Enterprise Sandbox), judge health check and preference-data audit (Fine-Tune and Eval), agent trace triage and context P&L (Agent Harness). Until 2 December 2026 these were five separate designs on this site, labelled Design (not built); the code turned out to exist in Voice-to-eMDR, so the designs were removed. Their pages remain in the git history.

## Publish it on GitHub Pages

1. Open the repository's **Settings → Pages**.
2. Under **Build and deployment**, choose **Deploy from a branch**, then branch `main` and folder `/ (root)`.
3. Save. The site appears a minute or two later at the address that page shows.

The address depends on the owner and the repository name. A repository named exactly `<owner>.github.io` is served at `https://<owner>.github.io/`. Any other name is served at `https://<owner>.github.io/<repository-name>/`. All links in the site are relative, so both work.

This repository is named `techshamiks555.github.io`, so it is served at `https://techshamiks555.github.io/`. `base_url` in `content.py` is set to that address. If the site ever moves to another account, rename the repository to `<owner>.github.io`, transfer it, and update `base_url`.

## Change something

Edit `content.py`, then:

```bash
python3 build.py     # regenerate the pages
python3 check.py     # run the publishing checks
```

Both scripts use the Python standard library only. Commit `content.py` together with the regenerated pages; the CI workflow fails if they differ.

Still open at the top of `content.py`:

- `email` is left empty on purpose, so no address appears on the site.
- `ai_note`, if the authorship wording should read differently.

To update the CV content, edit `CV` in `content.py`. To update the résumé download, replace `assets/resume.pdf`. To refresh Voice-to-eMDR, copy its new `site-export/` over `imports/voice-to-emdr/` and update the commit in `SOURCE.md` and in `V2E` in `content.py`.

## Rules the site follows

- Three status labels only: **Runnable**, **Demo on bundled data**, **Design (not built)**. A project keeps the label its repository has earned today.
- No number is shown as a result unless a ledger row backs it: raw result file, run date, model snapshot and interval.
- An external link goes into `content.py` only after the page was opened. Each entry was opened on the date recorded in `OPENED`.
- A block that does not exist yet (demo, evidence ledger, repository link) is left out, not mocked.
- An error found after publishing is fixed the same day, and the commit message says what changed.

## What `check.py` verifies

- Every internal link and anchor resolves.
- Every external link is in the verified list.
- Each page has one `h1`, a language, a viewport, the AI-authorship note and a last-updated date.
- No scripts, iframes or forms.
- Each Voice-to-eMDR page shows its status label and its claim exactly as exported, and every line of the imported `page.md` appears on it (only Links may drop a line whose address is not verified).
- Each capability appears on the home page and on its module's page with its evidence line, and any number in it cites a ledger row.
- Text and meaningful borders meet WCAG AA contrast in the light and dark schemes.

## Licences

- Site code and text: see `LICENSE` (The Unlicense, chosen by the owner).
- Font: Inter, under the SIL Open Font License 1.1. See `assets/fonts/OFL.txt`.
- `imports/voice-to-emdr/`: AGPL-3.0-or-later, the licence of the source repository. Not covered by `LICENSE`.
