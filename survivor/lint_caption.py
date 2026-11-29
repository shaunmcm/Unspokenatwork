#!/usr/bin/env python3
"""Usage: python3 lint_caption.py caption.txt  -> prints every banned-pattern hit; exit 1 if any."""
import re, sys
t = open(sys.argv[1]).read()
checks = [
 (r"—|–| -- ", "em/en dash"),
 (r"\b[Ii]t'?s not (just )?[^.]{1,60}\. ?It'?s\b", "It's not X. It's Y."),
 (r"\b(You're|You are|He's|That's|This is) not [^.]{1,50}(\.|,| and) ?(You're|You are|He's|That's|It's|you're) (just )?", "not X / Y flip"),
 (r"\bisn'?t [^.]{1,50}\. ?[A-Z][a-z]+ (is|are)\.", "isn't X. Y is. flip"),
 (r"(^|\n)Not [^.\n]{1,40}\. ?[A-Z][^.\n]{0,30}\.", "Not X. Y. fragment"),
 (r"That's not weakness", "That's not weakness"),
 (r"[Hh]ere'?s (the part|what) nobody (tells|explains|talks)", "stock cliffhanger"),
 (r"[Hh]old that thought|[Ss]tay with me|[Ll]et that sink in|[Rr]ead that again", "stock cliffhanger"),
 (r"\b(delve|navigate|journey|unlock|empower|game-changer|testament|landscape|crucial|embrace|thrive|resonate|elevate|seamless|transformative|realm|tapestry)\b", "banned word"),
 (r"\bI (learned|realized|figured out|believed)\b", "invented realization for Shaun (check)"),
 (r"\bfor (a long time|years|months)\b", "possible invented timeframe (check)"),
]
hits = []
for pat, name in checks:
    for m in re.finditer(pat, t, flags=re.I if name=="banned word" else 0):
        hits.append(f"{name}: ...{t[max(0,m.start()-25):m.end()+25].replace(chr(10),' ')}...")
tags = re.findall(r"#\w+", t)
if len(tags) != 5: hits.append(f"hashtags: {len(tags)} (need exactly 5)")
for need in ['Comment "EXIT" and I\'ll send you the quiz.', "Send this to a man who needs to hear it."]:
    if need not in t: hits.append("missing: " + need)
print("\n".join(hits) if hits else "CLEAN")
sys.exit(1 if hits else 0)
