# Obsidian Bridge

This workspace contains a minimal bridge between an Obsidian vault and any OpenAI-compatible GPT provider.

## What it does

- Uses `/Users/hackdion/Documents/ObsidianVault` as the shared workspace.
- Reads a Markdown prompt note from the vault.
- Sends it to an OpenAI-compatible chat completions endpoint.
- Writes the response back into the vault as Markdown.

## Quick Start

1. Copy `.env.example` to `.env`.
2. Fill in your API endpoint, API key, and model.
3. Edit the prompt note:
   `/Users/hackdion/Documents/ObsidianVault/00 Inbox/GPT Prompt.md`
4. Run:

```bash
python3 scripts/obsidian_gpt_bridge.py
```

The output note will be written to:
`/Users/hackdion/Documents/ObsidianVault/00 Inbox/GPT Reply.md`

## Notes

- This bridge targets OpenAI-compatible providers.
- Obsidian does not need a plugin for this first version; the vault itself is the shared channel.
