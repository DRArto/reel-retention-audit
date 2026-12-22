#!/usr/bin/env python3
import argparse,json,re

HINDI_SIGNALS = {"लेकिन", "क्यों", "सच", "कभी"}


def count_hindi_signals(text):
    # Keep Devanagari marks and joiners with the word, but split at danda (U+0964).
    words = re.findall(r"[\w\u0900-\u0963\u200c\u200d]+", text)
    return sum(word in HINDI_SIGNALS for word in words)


def audit(text,duration=30,wps=2.5):
    if wps<=0: raise ValueError("wps must be greater than 0")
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
def main():
    p=argparse.ArgumentParser(description="Score a short-video script before recording.")
    p.add_argument("file",nargs="?"); p.add_argument("--text"); p.add_argument("--duration",type=int,default=30)
    p.add_argument("--wps",type=float,default=2.5,help="narration pace in words per second (try 2.0 for Hindi/dramatic voiceover)")
    p.add_argument("--json",action="store_true",help="print score and notes as JSON for scripts and pipelines")
    a=p.parse_args()
    if not a.text and not a.file: p.error("give a script file or --text")
    if a.wps<=0: p.error("--wps must be greater than 0")
    text=a.text or open(a.file).read(); s,notes=audit(text,a.duration,a.wps)
    if a.json: print(json.dumps({"score":s,"max_score":100,"duration":a.duration,"wps":a.wps,"notes":notes},indent=2))
    else:
        print(f"Retention score: {s}/100"); [print("-",n) for n in notes]
if __name__=="__main__": main()
