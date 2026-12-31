# Reel Retention Audit

Score a short-video script before you record or generate it — and get the exact fixes.

Most scripts fail for boring, fixable reasons: slow hook, sentences too long to say, no curiosity gap, no comment question at the end. This audit checks those in seconds, offline, no API key.

## How to use (step by step)

No install and no dependencies — you only need Python 3.9+.

1. Clone the repo and enter it:
   ```bash
   git clone https://github.com/DRArto/reel-retention-audit.git
   cd reel-retention-audit
   ```
2. Check Python is available: `python3 --version` (3.9 or newer).
3. Save your script as a plain text file, one narration line per line (see `examples/good-script.txt`), or audit inline text with `--text`.
4. Run the audit against your target duration:
   ```bash
   python3 retention_audit.py examples/good-script.txt --duration 30
   ```
5. Read the score and fix every line that is not a pass, then re-run:
   ```text
   Retention score: 100/100
   - Hook: strong opening signal
   - Pacing: ~16s estimated at 2.5 words/sec, fits 30s
   - Sentences: all sayable in one breath
   - Curiosity: gaps/twists present
   - Detail: concrete number present
   - Ending: comment prompt inside the video
   ```
6. Only record/generate once the hook, pacing and ending checks pass — that is where most scripts lose viewers.

### Options
- `--text "SCRIPT"` — audit inline text instead of a file; a folder path audits every script in it.
- `--duration SECONDS` — target video length for the pacing check.
- `--wps N` — narration pace in words per second (try `2.0` for Hindi/dramatic voiceover).
- `--min-score N` — exit 1 if any script scores below N, for pre-post checks.
- `--json` — score and notes as JSON for pipelines.
- `python3 retention_audit.py --help` — full help. Tests: `python3 -m unittest discover -s tests -v`.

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
