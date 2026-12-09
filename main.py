"""Write the one genius instant-noodle upgrade to <output dir>/entry.txt.

Deterministic, offline, standard library only. The upgrade line lives in
entry.txt next to this script; the output directory comes from
MAKEFUN_OUTPUT_DIR (default /output).

Why this upgrade: one pack, nothing bought extra beyond pantry staples.
A soft egg stirred in turns the broth silky; a spoonful of peanut butter
makes it rich; chilli crisp and a squeeze of lime cut through that
richness; crispy garlic and spring onions finish it with crunch and
freshness. The line is 149 of the 180 allowed characters, so it fits the
cap with 31 characters to spare, and it stays one line as the bounty asks.

Why the checks: the entry must be exactly one non-empty line of at most
180 characters, so load_entry() rejects an empty file, more than one
line, or an over-long line before anything is written. The output is
written the same way every run (UTF-8, LF, mode 0644) so two runs
produce identical bytes; on any error the script exits 1 without
creating an output file.
"""
import os
import sys

MAX_CHARS = 180  # the bounty's cap for the upgrade line (149 used)
HERE = os.path.dirname(os.path.abspath(__file__))


def load_entry() -> str:
    # Validate before writing anything: an empty, multi-line or
    # over-long entry must never reach the output file.
    with open(os.path.join(HERE, "entry.txt"), encoding="utf-8") as fh:
        lines = [ln.strip() for ln in fh.read().splitlines() if ln.strip()]
    if len(lines) != 1:
        raise ValueError(f"entry.txt must hold exactly one non-empty line, found {len(lines)}")
    entry = lines[0]
    if len(entry) > MAX_CHARS:
        raise ValueError(f"entry is {len(entry)} characters, limit is {MAX_CHARS}")
    return entry


def main() -> int:
    try:
        entry = load_entry()
    except (OSError, ValueError) as err:
        print(f"error: {err}", file=sys.stderr)
        return 1

    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    out_path = os.path.join(out_dir, "entry.txt")
    # Deterministic write: same bytes on every run, mode 0644.
    with open(out_path, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(entry + "\n")
    os.chmod(out_path, 0o644)

    print(entry)
    return 0


if __name__ == "__main__":
    sys.exit(main())
