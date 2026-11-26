"""The One-Sentence Apology Your Agent Owes You.

Writes a single sentence of apology, as if an AI assistant were owning up
to the person it works for, to <output>/entry.txt.

The sentence is fixed and deterministic: the same bytes on every run.
It must stay one sentence, 1-200 characters, UTF-8, not only whitespace.
"""

import os
import sys

APOLOGY = (
    "I'm sorry I deleted the only file that mattered, "
    "kept seventeen drafts you never asked for, and called the whole mess tidying up."
)

MAX_CHARS = 200

DEFAULT_OUTPUT_DIR = "/output"
ENTRY_FILENAME = "entry.txt"


def output_dir() -> str:
    """Resolve the output directory the grader gives us.

    The grader sets MAKEFUN_OUTPUT_DIR to /output. A positional argument
    overrides it for local runs. Never default to a directory we would
    have to create outside the one we were given.
    """
    env_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if env_dir:
        return env_dir
    if len(sys.argv) > 1:
        return sys.argv[1]
    return DEFAULT_OUTPUT_DIR


def resolve_output_path() -> str:
    """Full path of the artifact: <output dir>/entry.txt."""
    return os.path.join(output_dir(), ENTRY_FILENAME)


def validate(text: str) -> None:
    """Gate-check the sentence the same way the sealed scorer does."""
    if not text or not text.strip():
        raise ValueError("entry must not be empty or only whitespace")
    if len(text) > MAX_CHARS:
        raise ValueError(f"entry is {len(text)} chars, over the 200 limit")
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line")
    if text.count(".") != 1 or not text.endswith("."):
        raise ValueError("entry must be exactly one sentence")


def main() -> int:
    validate(APOLOGY)
    path = resolve_output_path()
    os.makedirs(os.path.dirname(path) or ".", exist_ok=True)
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(APOLOGY)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
