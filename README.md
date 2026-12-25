# NULLWORKS / Carbon Copy

**Own your context. Change AI providers without starting from zero.**

[Open Carbon Copy](https://nullworks.systems/carbon-copy.html) · [Advanced tools](https://nullworks.systems/carbon-copy-advanced.html) · [AI Year in Review](https://nullworks.systems/carbon-copy-year.html)

Carbon Copy v1.9.1 is a free, local-first toolkit for reviewing and transferring accessible AI working context. It does not copy model internals or grant permission to act.

## Quick start

1. Copy the backup prompt into your current AI.
2. Review its JSON response. Remove private details and check guesses and corrections.
3. Load the reviewed JSON into Carbon Copy. Choose what to transfer.
4. Copy the restore bundle or give the reviewed JSON and restore prompt to your next AI.

For offline use, download this repository and keep the three HTML pages in the same folder. Open `carbon-copy.html`. Browser support for clipboard and local file handoffs varies. Save JSON locally if handoff is unavailable.

## Toolkit

- `carbon-copy.html` — simple backup and transfer.
- `carbon-copy-advanced.html` — card review, selective export, comparison and optional encrypted downloads.
- `carbon-copy-year.html` — local, approximate six-card recap.
- `EXTRACT.txt` and `RESTORE.txt` — portable prompts.
- `SAMPLE.json` and `PACKET-SCHEMA.json` — synthetic example and format.
- `tests/` and `build_site.py` — regression tests and packaging.

## Build and test

Run the four Node suites from the repository root.

```sh
node tests/test_logic.cjs
node tests/test_home.cjs
node tests/test_regressions.cjs
node tests/test_v191.cjs
python3 build_site.py --output ../carbon-copy-dist
```

The build produces the three pages and a complete offline review ZIP. The optional browser suite requires Python Playwright and Chromium. See `TEST-STATUS.md` for evidence and limitations.

## Privacy and limitations

The pages process packet content locally. Copying, sharing, email and printing are explicit user actions. Any AI you give a packet to can read it. Plaintext files and clipboard history need protection. Warnings are heuristic and can miss sensitive information or instructions. Review every entry and its metadata.

AI outputs may be incomplete or inaccurate. A valid JSON structure does not establish factual accuracy, and a new provider may need the packet again in a later chat.

## License

NULLWORKS-owned code in this release is available under the [MIT License](LICENSE). The historical original notice is retained in `LICENSE-ORIGINAL.txt`. Third-party material remains subject to its own terms.

Built by [NULLWORKS](https://nullworks.systems).
