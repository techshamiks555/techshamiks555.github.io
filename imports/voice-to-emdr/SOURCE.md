# Imported from Voice-to-eMDR

- Source: https://github.com/techshamiks555/voice-to-emdr, folder `site-export/` and `product/demo/workbench.webm`
- Commit: `e0989e7` (main, 2 December 2026)
- Copied: 2 December 2026, unchanged
- Licence: these files stay under the source repository's licence, AGPL-3.0-or-later. They are not covered by this repository's LICENSE.

The source repository writes `site-export/` with `scripts/site_export.py`: one `project.json` and one `page.md` per module and for the product, each claim citing a row in that module's evidence ledger. `build.py` reads this folder to make the Voice-to-eMDR pages.

To refresh: copy the new `site-export/` over this folder, update the commit above, then run `python3 build.py` and `python3 check.py`.
