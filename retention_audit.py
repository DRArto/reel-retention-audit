#!/usr/bin/env python3
import argparse,json,pathlib,re,sys

HINDI_SIGNALS = {"लेकिन", "क्यों", "सच", "कभी", "रुको", "सोचो", "असली", "झूठ", "हमेशा"}  # extended from Eljees Hindi signals (PR #2)


def count_hindi_signals(text):
    # Keep Devanagari marks and joiners with the word, but split at danda (U+0964).
    words = re.findall(r"[\w\u0900-\u0963\u200c\u200d]+", text)
    return sum(word in HINDI_SIGNALS for word in words)


def audit(text,duration=30,wps=2.5):
    if wps<=0: raise ValueError("wps must be greater than 0")
    if duration<=0: raise ValueError("duration must be greater than 0")
    if not text.strip(): raise ValueError("script is empty")
    lines=[l.strip() for l in text.strip().splitlines() if l.strip()] or [text.strip()]
    words=text.split(); score=0; notes=[]
    first=lines[0].lower()
    if ("?" in lines[0] or re.search(r"\d", lines[0])
            or any(w in first for w in ["but","nobody","myth","stop","never","you"])
            or count_hindi_signals(first)):
        score+=25; notes.append("Hook: strong opening signal")
    else: notes.append("Hook: add a question, number or contrast to line 1")
    est=len(words)/wps
    if est<=duration*1.1: score+=20; notes.append(f"Pacing: ~{est:.0f}s estimated at {wps:g} words/sec, fits {duration}s")
    else: notes.append(f"Pacing: ~{est:.0f}s estimated at {wps:g} words/sec, too long for {duration}s — cut {int(len(words)-duration*wps)} words")
    long_lines=[l for l in lines if len(l.split())>16]
    if not long_lines: score+=15; notes.append("Sentences: all sayable in one breath")
    else: notes.append(f"Sentences: {len(long_lines)} line(s) over 16 words — split them")
    import re as _re
    gaps=len(_re.findall(r"\b(but|so|then|nobody|twist|until)\b",text.lower()))
    gaps+=count_hindi_signals(text)
    if gaps>=2: score+=15; notes.append("Curiosity: gaps/twists present")
    else: notes.append("Curiosity: add a 'but / so / then' turn in the middle")
    if re.search(r"\d",text): score+=10; notes.append("Detail: concrete number present")
    else: notes.append("Detail: add one number or specific fact")
    ending=" ".join(lines[-2:]).lower()
    if "comment" in ending or "?" in ending: score+=15; notes.append("Ending: comment prompt inside the video")
    else: notes.append("Ending: put the comment question in the last 2 seconds, not only the caption")
    return score,notes
def audit_path(path,duration=30,wps=2.5):
    """Audit one .txt file, or every .txt file in a folder (sorted by name)."""
    path=pathlib.Path(path)
    if path.is_dir():
        files=sorted(path.glob("*.txt"))
        if not files: raise ValueError(f"no .txt scripts found in {path}")
    else:
        files=[path]
    results=[]
    for f in files:
        score,notes=audit(f.read_text(encoding="utf-8"),duration,wps)
        results.append({"file":str(f),"score":score,"max_score":100,"notes":notes})
    return results
def main():
    p=argparse.ArgumentParser(description="Score a short-video script before recording.")
    p.add_argument("file",nargs="?"); p.add_argument("--text"); p.add_argument("--duration",type=int,default=30)
    p.add_argument("--wps",type=float,default=2.5,help="narration pace in words per second (try 2.0 for Hindi/dramatic voiceover)")
    p.add_argument("--json",action="store_true",help="print score and notes as JSON for scripts and pipelines")
    p.add_argument("--min-score",type=int,default=None,help="exit 1 if any audited script scores below this (0-100), for pre-post checks")
    a=p.parse_args()
    if not a.text and not a.file: p.error("give a script file, a folder of .txt scripts, or --text")
    if a.wps<=0: p.error("--wps must be greater than 0")
    if a.duration<=0: p.error("--duration must be greater than 0")
    if a.min_score is not None and not 0<=a.min_score<=100: p.error("--min-score must be between 0 and 100")
    try:
        if a.text:
            s,notes=audit(a.text,a.duration,a.wps)
            results=[{"file":None,"score":s,"max_score":100,"notes":notes}]
        else:
            results=audit_path(a.file,a.duration,a.wps)
    except (OSError,ValueError) as e:
        p.error(str(e))
    if a.json:
        payload=results[0] if len(results)==1 else results
        if isinstance(payload,dict): payload={**payload,"duration":a.duration,"wps":a.wps}
        print(json.dumps(payload,indent=2))
    else:
        for r in results:
            label=f"{r['file']}: " if r["file"] and len(results)>1 else ""
            print(f"{label}Retention score: {r['score']}/100"); [print("-",n) for n in r["notes"]]
    if a.min_score is not None and any(r["score"]<a.min_score for r in results): sys.exit(1)
if __name__=="__main__": main()
