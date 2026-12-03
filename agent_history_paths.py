#!/usr/bin/env python3
"""
agent_history_paths.py — Zero-dependency inspector for local AI coding agent
session history paths on macOS and Linux.

Reports which agents have local session stores, file counts, disk usage,
and latest modification timestamps.
"""
import argparse
import datetime
import os
import pathlib
import sys

AGENTS = [
    {
        "name": "Claude Code",
        "paths": ["~/.claude/projects"],
        "format": "Per-project JSONL",
        "patterns": ["*.jsonl"],
    },
    {
        "name": "OpenAI Codex CLI",
        "paths": ["~/.codex/sessions"],
        "format": "Date-sharded rollout JSONL",
        "patterns": ["*.jsonl"],
    },
    {
        "name": "Cursor",
        "paths": [
            "~/Library/Application Support/Cursor/User/workspaceStorage",
            "~/.config/Cursor/User/workspaceStorage",
            "~/.cursor/projects",
        ],
        "format": "SQLite (state.vscdb) + transcripts",
        "patterns": ["state.vscdb", "*.jsonl"],
    },
    {
        "name": "GitHub Copilot Chat",
        "paths": [
            "~/Library/Application Support/Code/User/workspaceStorage",
            "~/.config/Code/User/workspaceStorage",
        ],
        "format": "Workspace JSON (chatSessions/)",
        "patterns": ["*chatSessions*/*.json", "*.json"],
    },
    {
        "name": "Grok CLI",
        "paths": ["~/.grok/sessions"],
        "format": "JSONL / JSON",
        "patterns": ["*.jsonl", "*.json"],
    },
    {
        "name": "OpenCode",
        "paths": ["~/.local/share/opencode"],
        "format": "SQLite (opencode.db)",
        "patterns": ["*.db", "*.sqlite*"],
    },
    {
        "name": "Google Antigravity",
        "paths": ["~/.gemini/antigravity/brain"],
        "format": "JSONL + conversation artifacts",
        "patterns": ["*.jsonl", "*.md"],
    },
]


def scan_agent(agent: dict) -> dict:
    total_files = 0
    total_bytes = 0
    latest_mtime = 0.0
    found_paths = []

    for raw in agent["paths"]:
        base = pathlib.Path(os.path.expanduser(raw))
        if not base.exists():
            continue
        found_paths.append(raw)
        for p in base.rglob("*"):
            if p.is_file():
                try:
                    st = p.stat()
                except OSError:
                    continue
                total_files += 1
                total_bytes += st.st_size
                if st.st_mtime > latest_mtime:
                    latest_mtime = st.st_mtime

    return {
        "name": agent["name"],
        "format": agent["format"],
        "found_paths": found_paths,
        "files": total_files,
        "mb": round(total_bytes / (1024 * 1024), 2),
        "latest": (
            datetime.datetime.fromtimestamp(latest_mtime).strftime("%Y-%m-%d %H:%M")
            if latest_mtime
            else "-"
        ),
    }


def main() -> int:
    parser = argparse.ArgumentParser(
        description="Inspect where AI coding agents store local session history."
    )
    parser.add_argument(
        "--all",
        action="store_true",
        help="Show all known agents even if no local history directory exists.",
    )
    args = parser.parse_args()

    results = [scan_agent(a) for a in AGENTS]
    if not args.all:
        results = [r for r in results if r["found_paths"]]

    if not results:
        print("No local AI coding agent history directories found. Pass --all to view paths.")
        return 0

    print(f"{'Agent':<22} {'Files':>7} {'Size (MB)':>10}  {'Last Modified':<16}  Path(s)")
    print("-" * 88)
    for r in results:
        paths_str = ", ".join(r["found_paths"]) or "(not found)"
        print(f"{r['name']:<22} {r['files']:>7} {r['mb']:>10.2f}  {r['latest']:<16}  {paths_str}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
