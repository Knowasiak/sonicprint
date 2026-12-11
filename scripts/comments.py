#!/usr/bin/env python3
"""Mine YouTube comments for what listeners feel and which moments they quote.

1. Fetch (no audio):  yt-dlp --skip-download --write-info-json --write-comments \
       --extractor-args "youtube:max_comments=400,all,0,0;comment_sort=top" -o "%(id)s" URL...
2. Analyse:           python scripts/comments.py *.info.json
Reports engagement, like-weighted timestamps per video, theme shares (by comments and by likes),
writing systems (a rough proxy for regions) and the most frequent word pairs.
"""
import collections, json, re, sys, unicodedata

THEMES = {
    "driving / night": r"\b(drive|driving|night ?drive|car|highway|road|3 ?am|2 ?am|midnight|night)\b",
    "sad / emotional": r"\b(sad|cry|cried|tears|heart|lonely|alone|pain|miss|lost|broken|feel|feelings|emotional)\b",
    "repeat / loop": r"\b(repeat|loop|replay|again and again|every day|100th|can.?t stop)\b",
    "chills": r"\b(chills|goosebumps|shiver)\b",
    "nostalgia": r"\b(nostalg\w*|memor\w*|remember|childhood|years ago)\b",
    "games / car culture": r"\b(gta|need for speed|nfs|initial d|forza|jdm|supra|skyline|drift|tokyo)\b",
    "gym / work / study": r"\b(gym|workout|study|studying|work|coding)\b",
    "voice / lyrics": r"\b(vocal|vocals|voice|singer|lyrics)\b",
    "drop / beat / bass": r"\b(drop|beat|bass|808)\b",
    "masterpiece": r"\b(masterpiece|peak|legend|goat|underrated|banger|fire)\b",
}
TS = re.compile(r"(?<!\d)(\d{1,2}):([0-5]\d)(?!\d)")

def main(files):
    vids = [json.load(open(f)) for f in files]
    allc = []
    print("== engagement")
    for d in vids:
        cm = d.get("comments") or []
        print(f"{d['id']}  {d['view_count']:,} views  likes/views {d.get('like_count', 0) / max(1, d['view_count']) * 100:.2f}%  {len(cm)} comments  {d['title'][:50]}")
        allc += [(d, c.get("like_count") or 0, c["text"]) for c in cm]
    print("\n== quoted timestamps (like-weighted, 5 s bins)")
    for d in vids:
        if d.get("duration", 0) > 900: continue
        h = collections.Counter()
        for c in d.get("comments") or []:
            for m in TS.finditer(c["text"]):
                s = int(m.group(1)) * 60 + int(m.group(2))
                if s <= d["duration"]: h[(s // 5) * 5] += 1 + (c.get("like_count") or 0) ** 0.5
        print(f"{d['title'][:40]:<40} " + ", ".join(f"{s // 60}:{s % 60:02d}({w:.0f})" for s, w in h.most_common(5)))
    print("\n== themes")
    tot, totl = len(allc), sum(l for _, l, _ in allc) + 1
    for k, p in THEMES.items():
        r = re.compile(p, re.I); hits = [l for _, l, t in allc if r.search(t)]
        print(f"{k:<20} {len(hits) / max(1, tot) * 100:5.1f}% of comments  {sum(hits) / totl * 100:5.1f}% of likes")
    sc = collections.Counter()
    for _, _, t in allc:
        letters = [ch for ch in t if ch.isalpha()]
        if letters: sc[collections.Counter(unicodedata.name(ch, "X").split()[0] for ch in letters).most_common(1)[0][0]] += 1
    print("\n== writing systems:", sc.most_common(8))
    stop = set("the a an and or to of in on for is it this that i you my me be with so just like im its was are at but all he his have one when what not can do get your from they we song music remix".split())
    bg = collections.Counter()
    for _, _, t in allc:
        w = [x for x in re.findall(r"[a-z']+", t.lower()) if x not in stop and len(x) > 2]
        bg.update(zip(w, w[1:]))
    print("\n== top word pairs:", [" ".join(k) for k, _ in bg.most_common(25)])

if __name__ == "__main__":
    main(sys.argv[1:])
