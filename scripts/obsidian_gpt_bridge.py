#!/usr/bin/env python3

import json
import os
import sys
from pathlib import Path
from urllib import error, request


def load_env_file(env_path: Path) -> None:
    if not env_path.exists():
        return
    for raw_line in env_path.read_text(encoding="utf-8").splitlines():
        line = raw_line.strip()
        if not line or line.startswith("#") or "=" not in line:
            continue
        key, value = line.split("=", 1)
        key = key.strip()
        value = value.strip().strip("'").strip('"')
        os.environ.setdefault(key, value)


def require_env(name: str) -> str:
    value = os.environ.get(name, "").strip()
    if not value:
        raise SystemExit(f"Missing required env var: {name}")
    return value


def build_paths() -> tuple[Path, Path]:
    vault = Path(
        os.environ.get(
            "OBSIDIAN_VAULT_PATH",
            "/Users/hackdion/Documents/obsidian-仓库/hackdion的知识库-obs",
        )
    ).expanduser()
    prompt_rel = os.environ.get("OBSIDIAN_PROMPT_FILE", "00 Inbox/GPT Prompt.md")
    reply_rel = os.environ.get("OBSIDIAN_REPLY_FILE", "00 Inbox/GPT Reply.md")
    return vault / prompt_rel, vault / reply_rel


def read_prompt(prompt_path: Path) -> str:
    if not prompt_path.exists():
        raise SystemExit(f"Prompt file does not exist: {prompt_path}")
    prompt = prompt_path.read_text(encoding="utf-8").strip()
    if not prompt:
        raise SystemExit(f"Prompt file is empty: {prompt_path}")
    return prompt


def call_openai_compatible(prompt: str) -> str:
    base_url = require_env("OPENAI_BASE_URL").rstrip("/")
    api_key = require_env("OPENAI_API_KEY")
    model = require_env("OPENAI_MODEL")
    temperature = float(os.environ.get("OPENAI_TEMPERATURE", "0.2"))

    payload = {
        "model": model,
        "messages": [
            {
                "role": "system",
                "content": "You are a concise Markdown assistant working inside an Obsidian vault.",
            },
            {"role": "user", "content": prompt},
        ],
        "temperature": temperature,
    }

    req = request.Request(
        f"{base_url}/chat/completions",
        data=json.dumps(payload).encode("utf-8"),
        headers={
            "Content-Type": "application/json",
            "Authorization": f"Bearer {api_key}",
        },
        method="POST",
    )

    try:
        with request.urlopen(req, timeout=120) as resp:
            body = resp.read().decode("utf-8")
    except error.HTTPError as exc:
        details = exc.read().decode("utf-8", errors="replace")
        raise SystemExit(f"HTTP {exc.code} calling provider: {details}") from exc
    except error.URLError as exc:
        raise SystemExit(f"Network error calling provider: {exc}") from exc

    data = json.loads(body)
    try:
        return data["choices"][0]["message"]["content"].strip()
    except (KeyError, IndexError, TypeError) as exc:
        raise SystemExit(f"Unexpected provider response: {body}") from exc


def write_reply(reply_path: Path, prompt_path: Path, reply: str) -> None:
    reply_path.parent.mkdir(parents=True, exist_ok=True)
    content = "\n".join(
        [
            "# GPT Reply",
            "",
            f"Source prompt: `{prompt_path.name}`",
            "",
            reply,
            "",
        ]
    )
    reply_path.write_text(content, encoding="utf-8")


def main() -> int:
    repo_root = Path(__file__).resolve().parent.parent
    load_env_file(repo_root / ".env")
    prompt_path, reply_path = build_paths()
    prompt = read_prompt(prompt_path)
    reply = call_openai_compatible(prompt)
    write_reply(reply_path, prompt_path, reply)
    print(f"Wrote reply to {reply_path}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
