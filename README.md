# Reel Retention Audit

Score a short-video script before you record or generate it — and get the exact fixes.

Most scripts fail for boring, fixable reasons: slow hook, sentences too long to say, no curiosity gap, no comment question at the end. This audit checks those in seconds, offline, no API key.

## Quick start
```bash
python3 retention_audit.py examples/good-script.txt --duration 30
python3 retention_audit.py --text "Today we will learn about history. It is very old."
# Slower narration (Hindi / dramatic voiceover) and machine-readable output:
python3 retention_audit.py examples/good-script.txt --duration 30 --wps 2.0 --json
# Audit a whole folder of scripts, and fail (exit 1) if any scores under 70:
python3 retention_audit.py examples/ --duration 30 --min-score 70
```

`--wps` sets your narration pace in words per second (default 2.5), so the
pacing check matches how you actually speak. `--json` prints the score and
notes as JSON, for chaining into other creator scripts.

## Checks (100 points)
- Hook in the first line: question, number, contrast or curiosity word.
- Pacing: estimated speaking time vs your target duration.
- Sentence length: lines a narrator can actually say.
- Curiosity gaps: "but", "so", "then", "nobody", twists.
- Concrete detail: numbers and specifics beat vague claims.
- Ending: a comment question / vote in the last lines, not only in the caption.

## Who this helps
Explainer and story creators who want a second opinion before spending generation credits.

Roadmap: Hindi scripts, hook-only mode. MIT licensed.
