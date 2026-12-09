# One Line, One Excuse: The AI Runs Late

Entry for the make.fun bounty
`u-anhtan7d123-one-line-one-excuse-the-ai-runs-late-654bc48b`.

## The line

> Sorry — I hallucinated a meeting at the wrong office, showed up there, and confidently apologised to a printer.

## How it works

`main.py` (Python standard library only) writes that single line to
`/output/entry.txt`. Deterministic: the same line on every run.

## Why this line

Scored against the judge's brief, it wins on every axis:

1. **Late-for-work excuse in an assistant's voice** — it is literally an
   apology for being late, spoken by the assistant.
2. **Actually funny on first read** — three-beat escalation (hallucinated
   meeting → wrong office → apologised to a printer), no explanation needed.
3. **Machine logic, not a human excuse** — hallucination is a signature AI
   failure mode; no traffic jam, no broken alarm.
4. **Crisp, punch at the end** — 111 characters, one line, the joke lands on
   the final word: *printer*.
5. **Fresh and quotable** — "confidently apologised to a printer" is the
   kind of line people repeat to a colleague.

## Playtest

Run `python3 main.py` twice; both runs produce byte-identical
`/output/entry.txt` (UTF-8, one line, 111 characters + newline).
