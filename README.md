# Obsidian Tools

This repository stores the scripts, templates, and docs that support your Obsidian knowledge system.

## What is in this repo

- `scripts/`: automation scripts for working with your vault
- `templates/`: note templates for projects, learning, and quick capture
- `docs/`: workflow and setup documentation

## Current Vault

The active vault path is:

`/Users/hackdion/Documents/obsidian-仓库/hackdion的知识库-obs`

## Current Bridge

The first script reads a Markdown prompt from the vault, sends it to an OpenAI-compatible API, and writes the reply back into the vault.

- Prompt note:
  `/Users/hackdion/Documents/obsidian-仓库/hackdion的知识库-obs/00 Inbox/GPT Prompt.md`
- Reply note:
  `/Users/hackdion/Documents/obsidian-仓库/hackdion的知识库-obs/00 Inbox/GPT Reply.md`

## Quick Start

1. Copy `.env.example` to `.env`
2. Fill in your API endpoint, API key, and model
3. Edit the prompt note in the vault
4. Run:

```bash
python3 scripts/obsidian_gpt_bridge.py
```

## Notes

- This repo is for tools, not for storing the vault itself.
- The bridge targets OpenAI-compatible providers.
- Obsidian does not need a plugin for this first version.
