# Portfolio site

Status: **Design (not built)** for all five projects, as of 11 November 2026.

This repository holds a static site: a home page, five project summaries and a changelog. It shows each project at its true status. Today that means five designs, no measured results, no demos and no project repositories.

AI agents wrote this site's code and text under the owner's direction and review.

## What is here

| Path | What it is |
| --- | --- |
| `index.html` | Home: positioning, the five-step loop, five project summaries |
| `projects/<name>/index.html` | One page per project, all on the same template |
| `changelog/index.html` | Dated releases and corrections |
| `assets/site.css` | The only stylesheet. No JavaScript, no trackers, no forms |
| `content.py` | Every word and every external link on the site |
| `build.py` | Generates the pages from `content.py` |
| `check.py` | Publishing checks |

The five projects, in build order: Context P&L, Judge Health Check, Preference Dataset Linter, Legacy Integration Sandbox, Agent Trace Triage.

## Publish it on GitHub Pages

1. Open the repository's **Settings → Pages**.
2. Under **Build and deployment**, choose **Deploy from a branch**, then branch `main` and folder `/ (root)`.
3. Save. The site appears a minute or two later at the address that page shows.

The address depends on the repository name. A repository named exactly `<username>.github.io` is served at `https://<username>.github.io/`. Any other name is served at `https://<username>.github.io/<repository-name>/`. All links in the site are relative, so both work.

## Change something

Edit `content.py`, then:

```bash
python3 build.py     # regenerate the pages
python3 check.py     # run the publishing checks
```

Both scripts use the Python standard library only. Commit `content.py` together with the regenerated pages; the CI workflow fails if they differ.

Things the owner still has to fill in at the top of `content.py`:

- `display_name` (the GitHub handle is shown until then)
- `email`, `linkedin_url`, `resume_path`
- `base_url`, once the Pages address is final
- `ai_note`, if the authorship wording should read differently

## Rules the site follows

- Three status labels only: **Runnable**, **Demo on bundled data**, **Design (not built)**. A project keeps the label its repository has earned today.
- No number is shown as a result unless a ledger row backs it: raw result file, run date, model snapshot and interval.
- An external link goes into `content.py` only after the page was opened. Each entry was opened on the date recorded in `OPENED`.
- A block that does not exist yet (demo, evidence ledger, repository link) is left out, not mocked.
- An error found after publishing is fixed the same day and logged in the changelog.

## What `check.py` verifies

- Every internal link and anchor resolves.
- Every external link is in the verified list.
- Each page has one `h1`, a language, a viewport, the AI-authorship note and a last-updated date.
- No scripts, iframes or forms.
- A design page says "No measured result yet" and "Not runnable yet" and shows no demo or ledger block.
- "How it works" prose stays within 150 words; each page lists three to five skills.
- Text and meaningful borders meet WCAG AA contrast in the light and dark schemes.

## Licences

- Site code and text: see `LICENSE` (The Unlicense, chosen by the owner).
- Font: Public Sans, under the SIL Open Font License 1.1. See `assets/fonts/OFL.txt`.
