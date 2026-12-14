#!/usr/bin/env python3
"""Write one single-sentence excuse for being late.

The excuse is assembled from three clause parts (apology, culprits, demand)
so the joke's structure is explicit in code, then validated against the
competition gate before it is written out. Fully deterministic: no clock,
no randomness, no input, no network.
"""

from dataclasses import dataclass
from pathlib import Path

MAX_CHARS = 160  # competition gate: 1..160 UTF-8 characters


@dataclass(frozen=True)
class ExcuseParts:
    apology: str
    culprits: str
    demand: str

    def render(self) -> str:
        return f"{self.apology} — {self.culprits} {self.demand}."


PARTS = ExcuseParts(
    apology="Sorry I'm late",
    culprits="my keys, wallet, and one shoe had unionized this morning",
    demand="and demanded to be found separately, with breaks",
)


def validate(text: str) -> str:
    """Enforce the gate locally so a bad edit fails loudly, not silently."""
    if not text.strip():
        raise ValueError("excuse must not be blank")
    if len(text) > MAX_CHARS:
        raise ValueError(f"excuse is {len(text)} chars, gate allows {MAX_CHARS}")
    if text.count(".") != 1 or not text.endswith("."):
        raise ValueError("excuse must be exactly one sentence")
    if "\n" in text:
        raise ValueError("excuse must be one line")
    text.encode("utf-8")  # gate requires UTF-8 text
    return text


def output_path() -> Path:
    """The grader provides /output; fall back to ./output for local runs."""
    primary = Path("/output")
    try:
        primary.mkdir(parents=True, exist_ok=True)
        probe = primary / ".write-probe"
        probe.write_text("", encoding="utf-8")
        probe.unlink()
        return primary / "entry.txt"
    except OSError:
        local = Path("output")
        local.mkdir(parents=True, exist_ok=True)
        return local / "entry.txt"


def main() -> None:
    text = validate(PARTS.render())
    path = output_path()
    path.write_text(text + "\n", encoding="utf-8")
    print(text)


if __name__ == "__main__":
    main()
