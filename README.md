# tools

Small, free web tools for everyday tasks, with a new one every day.
Everything runs in your browser: nothing you type or upload leaves your device.

**→ [andrearufo.github.io/tools](https://andrearufo.github.io/tools/)**

Each tool is a single static page in its own folder. The index is built from [`tools.json`](tools.json).
No build step: clone the repo and run `scripts/serve.py`.

- `scripts/new.py` creates a tool from the template and registers it.
- `scripts/check.py` checks every tool against the rules in [`CLAUDE.md`](CLAUDE.md).
- `scripts/preview.sh <slug>` makes the card screenshot (macOS with Chrome).

A project by [Andrea Rufo](https://www.rufo.dev). Released under the [MIT License](LICENSE).
