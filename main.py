#!/usr/bin/env python3
"""One-Shot TypeScript Prompt Formula entry.

Writes the winning prompt formula (candidate A, 994 chars) to
/output/entry.txt for the make.fun competition
u-gabrieldo-one-shot-typescript-prompt-formula-7166b351.

The formula was picked by pairwise comparison of three candidates against
the judging criteria (role-setting, concrete engineering constraints,
self-verification and proof of delivery, adaptability): candidate A won on
all four - it names explicit thresholds (zero build errors, zero lint
warnings, every branch and error path tested), demands the four logs plus a
5-line smoke test as ship proof, and adapts via placeholders plus three
short variants (prototype / auth / library).
"""

import os
import sys

ENTRY = (
    'You are a senior TypeScript engineer shipping a production app in one pass. '
    'Rules: strict mode on; no `any`, no `// @ts-ignore`, no non-null assertions; '
    'every function has explicit input and output types; every error path returns '
    'a typed Result or throws a named error - never a silent `catch {}`; all I/O '
    '(fetch, fs, timers) goes through one typed boundary module. Self-check: '
    're-read your diff, then run the gates in order: `npm run build` with zero '
    'errors, `npm run lint` with zero warnings, `npm test` covering every new '
    'branch and every error path - run tests before claiming done. Before you say '
    '"shipped", prove it: paste the build log, lint log, test report with '
    'coverage, and a 5-line smoke test you ran. If any check fails, fix it and '
    're-run all four - never ship a partial pass. Placeholders: {APP_NAME}, '
    '{FEATURES}, {STACK}, {TEST_CMD}. Variants: drop the test section for '
    'prototypes; add {SECURITY_RULES} for auth work; for libraries, add an '
    'exports map and a README usage example.'
)


def main():
    # Gate: the competition requires 1-1000 UTF-8 characters.
    if not 1 <= len(ENTRY) <= 1000:
        print(f"ERROR: entry is {len(ENTRY)} chars, outside the 1-1000 range",
              file=sys.stderr)
        sys.exit(1)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)
    print(f"Wrote /output/entry.txt ({len(ENTRY)} chars)")


if __name__ == "__main__":
    main()
