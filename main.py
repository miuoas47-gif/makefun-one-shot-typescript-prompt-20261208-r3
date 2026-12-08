#!/usr/bin/env python3
"""Write the One-Shot TypeScript Prompt Formula entry to entry.txt.

Stdlib only. No arguments, no network, no clock, no randomness.
Writes exactly one file, entry.txt, to $MAKEFUN_OUTPUT_DIR
(fallback /output), mode 0644.
"""

import os

FORMULA = """You are a senior TypeScript engineer. Build [APP] — [FEATURES] — on [STACK]. Ship a clean, zero-bug app in one pass.
Type strictly: tsconfig strict:true, noImplicitAny. No `any`, no `as any`, no @ts-ignore, no @ts-expect-error, no non-null assertions. Type every signature and return; narrow unknowns, never cast.
Errors: model every failure as Result<T, E> or discriminated union. Never throw strings or untyped errors; handle every failure path with an explicit branch and a user message.
Tests: unit-test every module plus one happy-path integration test, written alongside the code.
Gates, all non-negotiable before done: `tsc --noEmit`, `eslint`, full test suite green.
Verify: run the gates, fix every failure, repeat until green, then paste passing output with a checklist (types, errors, tests, gates) before writing "shipped".
Reuse: fill in [APP], [FEATURES], [STACK]; add [CONSTRAINTS] for extras; for a tiny script, drop the integration test.
"""


def main():
    # Self-check the competition gate before writing anything.
    if not (1 <= len(FORMULA) <= 1000 and FORMULA.strip()):
        raise SystemExit("entry must be 1-1000 characters, not only whitespace")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(FORMULA)
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
