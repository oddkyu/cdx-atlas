#!/usr/bin/env bash
set -euo pipefail

# 1. Install CDX Atlas v2.0.0 from PyPI (choose uv, pip, or pipx)
if command -v uv >/dev/null 2>&1; then
  uv tool install cdx-atlas
else
  pip install -U cdx-atlas
fi

# 2. Auto-register across Claude Code, Cursor, VS Code (Copilot), Codex CLI & Antigravity
cdx-atlas --install

# 3. Optional: initialize workspace-local rules inside your current repository
# cdx-atlas --init-project .

# 4. Optional: store shared SQLite memory & license on a custom local drive
# cdx-atlas --install --data-dir "/path/to/my_atlas_data"

# 5. Verify version, status & local token savings stats
cdx-atlas --version
cdx-atlas --stats
