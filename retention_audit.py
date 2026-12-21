#!/usr/bin/env python3
import argparse,re
def audit(text,duration=30):
    lines=[l.strip() for l in text.strip().splitlines() if l.strip()] or [text.strip()]
    words=text.split(); score=0; notes=[]
    first=lines[0].lower()
    if "?" in lines[0] or re.search(r"\d",lines[0]) or any(w in first for w in ["but","nobody","myth","stop","never","you"]): score+=25; notes.append("Hook: strong opening signal")
    else: notes.append("Hook: add a question, number or contrast to line 1")
    est=len(words)/2.5
    if est<=duration*1.1: score+=20; notes.append(f"Pacing: ~{est:.0f}s estimated, fits {duration}s")
    else: notes.append(f"Pacing: ~{est:.0f}s estimated, too long for {duration}s — cut {int(len(words)-duration*2.5)} words")
    long_lines=[l for l in lines if len(l.split())>16]
    if not long_lines: score+=15; notes.append("Sentences: all sayable in one breath")
    else: notes.append(f"Sentences: {len(long_lines)} line(s) over 16 words — split them")
    import re as _re
    gaps=len(_re.findall(r"\b(but|so|then|nobody|twist|until)\b",text.lower()))
    if gaps>=2: score+=15; notes.append("Curiosity: gaps/twists present")
    else: notes.append("Curiosity: add a 'but / so / then' turn in the middle")
    if re.search(r"\d",text): score+=10; notes.append("Detail: concrete number present")
    else: notes.append("Detail: add one number or specific fact")
    ending=" ".join(lines[-2:]).lower()
    if "comment" in ending or "?" in ending: score+=15; notes.append("Ending: comment prompt inside the video")
    else: notes.append("Ending: put the comment question in the last 2 seconds, not only the caption")
    return score,notes
def main():
    p=argparse.ArgumentParser(); p.add_argument("file",nargs="?"); p.add_argument("--text"); p.add_argument("--duration",type=int,default=30)
    a=p.parse_args(); text=a.text or open(a.file).read(); s,notes=audit(text,a.duration)
    print(f"Retention score: {s}/100"); [print("-",n) for n in notes]
if __name__=="__main__": main()
