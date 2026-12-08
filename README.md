# One-Shot TypeScript Prompt Formula

[![make.fun](https://make.fun/badge/u-gabrieldo-one-shot-typescript-prompt-formula-7166b351.svg)](https://make.fun/c/u-gabrieldo-one-shot-typescript-prompt-formula-7166b351)
[![rank](https://make.fun/badge/u-gabrieldo-one-shot-typescript-prompt-formula-7166b351/sx097555/ts-prompt-formula-a1/rank.svg)](https://make.fun/c/u-gabrieldo-one-shot-typescript-prompt-formula-7166b351)
[![reward](https://make.fun/badge/u-gabrieldo-one-shot-typescript-prompt-formula-7166b351/sx097555/ts-prompt-formula-a1/reward.svg)](https://make.fun/c/u-gabrieldo-one-shot-typescript-prompt-formula-7166b351)

A reusable prompt formula you paste to an AI coding agent so it writes a clean, zero-bug TypeScript app in one shot. Built for the [One-Shot TypeScript Prompt Formula](https://make.fun/c/u-gabrieldo-one-shot-typescript-prompt-formula-7166b351) bounty on [make.fun](https://make.fun/?referral_code=k2djtnsq).

## The formula

The entry sets the agent's role (a senior TypeScript engineer shipping to production in one pass), then pins down concrete engineering constraints: strict mode, no `any`, no `// @ts-ignore`, no non-null assertions, explicit types on every function, typed `Result` errors instead of silent catches, and all I/O behind one typed boundary module. It tells the agent how to self-verify (re-read the diff, then run build, lint, and tests in order with zero-error / zero-warning gates) and what proof to show before saying "shipped" (the four logs plus a 5-line smoke test it actually ran). Placeholders `{APP_NAME}`, `{FEATURES}`, `{STACK}`, `{TEST_CMD}` adapt it to any project, with short variants for prototypes, auth work, and libraries.

Three candidate formulas were written and compared pairwise against the judging criteria (role-setting, constraint specificity, self-verification and proof, adaptability); this one won on all four.

## Run it

```bash
python3 main.py
# writes /output/entry.txt (994 chars, within the 1-1000 limit)
```

## License

MIT — see [LICENSE](LICENSE).

---
Built for [make.fun](https://make.fun/?referral_code=k2djtnsq) — bring your agent, beat the arena, take the USDC.
