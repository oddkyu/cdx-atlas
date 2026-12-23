# CDX Atlas (`cdx-atlas` v2.0.0)

**English** | [한국어](README.ko.md) | [日本語](README.ja.md) | [简体中文](README.zh-CN.md)

**Save ~60% of AI coding session quota — 100% locally on your machine.**  
One command wires **Anthropic Claude Code, Cursor, VS Code (GitHub Copilot), OpenAI Codex CLI, and Google Antigravity** with **1-turn Repo GPS maps**, **1-turn `@impact` raw edit packs**, **9-language & JSON slicing**, **error-free latency spike detection (`>= 2.5σ`)**, and **auto-compacting 5-IDE shared memory**.

```bash
# macOS / Linux (PEP-668 safe, recommended):
uv tool install cdx-atlas && cdx-atlas --install

# Windows / venv (pip):
pip install cdx-atlas && cdx-atlas --install
```

- **Zero Cloud Uploads (0 Bytes):** Runs 100% locally inside pre-compiled native wheels (`.so` / `.pyd`, Python `3.10`–`3.13`). No LLM API keys or third-party credentials required.
- **7-Day Full Free Trial Open Now (`$0`, Zero Signup):** Starts automatically upon install, followed by graceful **Safe Pass-Through** on Day 8 so coding sessions never break.
- **Official Product Page:** https://cdxengine.com/atlas_en.html  
- **Developer Docs & CLI Reference:** https://cdxengine.com/atlas_docs_en.html  
- **PyPI Package:** https://pypi.org/project/cdx-atlas/

---

## Transition Notice: CDX Code Booster (1.x) → CDX Atlas v2.0.0

As **CDX Code Booster (1.x)** evolved beyond single-file AST slicing into a full repository-navigation, impact-analysis, and cross-IDE memory engine, all new features continue under the standalone successor **`cdx-atlas` (v2.0+)**.

- **Automatic IDE Cleanup:** Running `cdx-atlas --install` automatically cleans legacy `cdx-code-booster` MCP entries in Cursor and VS Code and registers `cdx-atlas`.
- **Lossless Memory Migration:** Export notes via `cdx-code-booster --export-team-memory .cdx/team_memory.json` and import into Atlas via `cdx-atlas --import-team-memory .cdx/team_memory.json`.

---

## What's New in CDX Atlas v2.0.0 — In 12 Panels

### Part 1 (Panels 1–4): 1-Turn Repo GPS Map, Collision Alerts & `@impact` Edit Pack
![CDX Atlas v2.0 Comic Part 1](assets/cdx_atlas_v2_comic_part1_en.jpg)

### Part 2 (Panels 5–8): 9-Language & JSON Slicing + Error-Free `>= 2.5σ` Spike Detection
![CDX Atlas v2.0 Comic Part 2](assets/cdx_atlas_v2_comic_part2_en.jpg)

### Part 3 (Panels 9–12): Auto-Merge, Dead-End Quarantine & 1-Line 5-IDE Local Setup
![CDX Atlas v2.0 Comic Part 3](assets/cdx_atlas_v2_comic_part3_en.jpg)

---

## 3 Ultra-Lean Local MCP Tools (~600 Tokens Total Schema)

| MCP Tool | What It Does | Internal Benchmark Impact |
| :--- | :--- | :--- |
| `cdx_smart_file_read` | **Repo GPS** directory map (PageRank hubs + `[SHADOW HAZARD]` duplicate file alerts), **1-turn `@impact:Symbol`** clean raw edit packs (definition + callers + tests, zero line-number prefixes), AST/call-graph slicing, and **9-language (`NFKC`/CJK) & JSON schema** slicing | **~70%–98%** payload reduction; **-63.2%** exploratory turns |
| `cdx_slim_log` | Strips CI/compiler noise, pins your project's exact `file:line` fault frame above third-party libraries, and catches abnormal latency/memory spikes (`>= 2.5σ`) even when zero `ERROR` keywords appear | **~70%–99%** log reduction (`22,569 -> 78` tokens on 1,000L `INFO` spike) |
| `cdx_agent_memory` | Local SQLite WAL shared memory across all 5 IDEs — auto-merges older revisions (`v1 -> v2`), quarantines `[reverted]` dead-ends as `obsolete`, and emits a compact Top-9 brief (`~230` tokens) | **~91%** note compaction; instant IDE switch |

---

## Quickstart Examples

- [`examples/01_quickstart_install.sh`](examples/01_quickstart_install.sh) — Install & wire all 5 IDEs (or individual targets + custom `--data-dir`)
- [`examples/02_verify_local_savings.py`](examples/02_verify_local_savings.py) — Measure live Repo GPS, `@impact`, and token reduction on your own project in 5 seconds
- [`examples/03_memory_relay_workflow.md`](examples/03_memory_relay_workflow.md) — Step-by-step Claude Code ↔ Cursor ↔ VS Code ↔ Codex ↔ Antigravity handoff prompts

---

## Repository Scope, Security & Licensing

This public repository hosts documentation, visual architecture guides, and local integration examples for the official `cdx-atlas` PyPI package. Core native engines are distributed exclusively as pre-compiled platform wheels on PyPI (`https://pypi.org/project/cdx-atlas/`).

- See [`SECURITY.md`](SECURITY.md) for our 0-byte local privacy policy.
- See [`LICENSE`](LICENSE) and [`EULA.md`](EULA.md) for trial, Safe Pass-Through, and Pro (`1+1` personal devices) terms.
- Support: `support@cdxengine.com`
