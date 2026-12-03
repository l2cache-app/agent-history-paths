# Where AI Coding Agents Store Session History (macOS & Linux)

A zero-dependency CLI and reference map for locating local AI coding agent session history across **Claude Code**, **OpenAI Codex CLI**, **Cursor**, **GitHub Copilot**, **Grok CLI**, **OpenCode**, and **Google Antigravity**.

## Quick Reference Map

| Coding Agent | macOS / Linux Storage Path | Format |
| :--- | :--- | :--- |
| **Claude Code** | `~/.claude/projects/<project>/<session-id>.jsonl` | Per-project JSONL |
| **OpenAI Codex CLI** | `~/.codex/sessions/YYYY/MM/DD/rollout-*.jsonl` | Date-sharded JSONL |
| **Cursor** | `~/Library/Application Support/Cursor/User/workspaceStorage/*/state.vscdb` | SQLite + transcripts |
| **GitHub Copilot Chat** | `~/Library/Application Support/Code/User/workspaceStorage/*/chatSessions/` | JSON per session |
| **Grok CLI** | `~/.grok/sessions/` | JSONL / JSON |
| **OpenCode** | `~/.local/share/opencode/opencode.db` | SQLite DB |
| **Google Antigravity** | `~/.gemini/antigravity/brain/<conversation-id>/` | JSONL + artifacts |

## Run the Inspector CLI

No external packages required (Python 3.9+):

```bash
python3 agent_history_paths.py
# Or show all known paths even if not present locally:
python3 agent_history_paths.py --all
```

## Searching & Viewing Sessions Without Raw `grep`

* **In-Browser (Free, Private):** Inspect `.jsonl` and `rollout-*.jsonl` files locally in your browser with the [Claude & Codex Session Viewer](https://l2cache.app/en/tools/claude-session-viewer).
* **Native Mac App:** [L2Cache for Mac](https://l2cache.app/en/best-coding-session-viewer-apps) indexes all 7 agent stores alongside terminal command history, clipboard history, and screenshot OCR in one local SQLite FTS5 search — plus an active Cold-Resume Guard to avoid burning prompt-cache quotas.
* **Comparisons:** [L2Cache vs Agent-Sessions](https://l2cache.app/en/l2cache-vs-agent-sessions) · [L2Cache vs CCAssist](https://l2cache.app/en/l2cache-vs-ccassist).

## License

MIT
