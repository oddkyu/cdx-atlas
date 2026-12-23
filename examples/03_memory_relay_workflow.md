# 5-IDE Shared Memory Relay & Legacy Migration Workflow

CDX Atlas stores project-scoped shared memory locally in `~/.cdx_atlas/booster_vault.sqlite` (SQLite WAL mode) so **Claude Code, Cursor, VS Code (Copilot), OpenAI Codex CLI, and Google Antigravity** share the exact same architectural state.

## 1. 3-Step Cross-IDE Relay Prompts

### Step 1 — Checkpoint before switching IDEs (e.g., Claude Code)
```text
Save our current checkout webhook refactor summary, modified files, and remaining TODOs
to CDX memory under project "checkout-api" with key "webhook-auth".
```
*(Older keys like `webhook-auth-v1` are automatically marked `superseded` when `webhook-auth-v2` is saved.)*

### Step 2 — Quarantine reverted dead-ends (Optional)
```text
Save an obsolete note to CDX memory under project "checkout-api":
"[reverted] Synchronous DB lock inside webhook handler caused 504 timeouts under load."
```

### Step 3 — Resume on Turn 1 in your next IDE (Cursor / VS Code / Codex / Antigravity)
```text
Recall CDX memory for project "checkout-api" and continue implementing the remaining TODOs.
```

## 2. Migrating Notes from Legacy CDX Code Booster (1.x)

```bash
# 1. Export notes from legacy v1.x (SHA-256 verified JSON pack)
cdx-code-booster --export-team-memory .cdx/team_memory.json --project checkout-api

# 2. Install CDX Atlas v2.0.0 (auto-cleans old Cursor/VS Code booster entries)
pip install -U cdx-atlas && cdx-atlas --install

# 3. Import notes cleanly into CDX Atlas
cdx-atlas --import-team-memory .cdx/team_memory.json --project checkout-api
```
