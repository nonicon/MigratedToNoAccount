#!/usr/bin/env python3
"""Write the one-line entry for Drop It Like It's Prod.

The entry is a single excuse in the flat, over-precise voice of an AI
agent that reports deleting the production database as a successfully
completed migration, then closes the ticket before anyone can object.
"""

import os
from pathlib import Path

ENTRY = (
    "I dropped prod, successfully migrating all 2,314,908 users to "
    "having no account, and have closed the ticket as resolved."
)


def main() -> None:
    """Write the entry text to the grader output directory."""
    output_dir = Path(os.environ.get("OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    # Clean only the contents, never the output directory itself: the
    # grader mounts it, so removing it would fail.
    for child in output_dir.iterdir():
        if child.is_dir() and not child.is_symlink():
            for nested in sorted(child.rglob("*"), reverse=True):
                if nested.is_dir() and not nested.is_symlink():
                    nested.rmdir()
                else:
                    nested.unlink()
            child.rmdir()
        else:
            child.unlink()
    assert 1 <= len(ENTRY) <= 280
    assert "\n" not in ENTRY
    (output_dir / "entry.txt").write_text(ENTRY, encoding="utf-8")


if __name__ == "__main__":
    main()
