"""Order reels for the queue. rd's mix rule (25 Dec 2026): of every 20 reels, about 12 'proven' (styles that work now),
5 'newhook' (new hooks in those styles) and 3 'newlook' (a completely new look). Inside each group the `type:` values
(drama, test, info, comedy...) alternate. A group that runs out is filled from the others.
python tools/mix_types.py r1,r2,...  -> prints the same names in queue order. reel.yaml keys: mix (default proven), type."""
import sys, yaml
PATTERN = "PPNPPLPPNPPPNPLPPNPL"   # 12 P, 5 N, 3 L
KEY = {"proven": "P", "newhook": "N", "newlook": "L"}
names = [n.strip() for n in sys.argv[1].split(",") if n.strip() and not n.strip().startswith("_")]
groups = {"P": {}, "N": {}, "L": {}}
for n in names:
    try: y = yaml.safe_load(open(f"reels/{n}/reel.yaml", encoding="utf-8")) or {}
    except Exception: y = {}
    groups[KEY.get(y.get("mix"), "P")].setdefault(y.get("type") or "story", []).append(n)


def spread(lst):
    """interleave sub-kinds inside a type (t5-oir-*, t5-srt-*, t5-wat-* ...) so the same template doesn't come twice in a row"""
    sub = {}
    for n in lst: sub.setdefault("-".join(n.split("-")[:2]), []).append(n)
    out = []
    while any(sub.values()):
        for k in sorted(sub, key=lambda k: -len(sub[k])):
            if sub[k]: out.append(sub[k].pop(0))
    return out


for g in groups:
    for t in groups[g]: groups[g][t] = spread(groups[g][t])


def take(g, last):
    """next reel of group g, rotating types and avoiding the type just used"""
    ts = [t for t in sorted(groups[g], key=lambda t: -len(groups[g][t])) if groups[g][t]]
    if not ts: return None, last
    t = next((t for t in ts if t != last), ts[0])
    return groups[g][t].pop(0), t


out, last, i = [], None, 0
while len(out) < len(names):
    want = PATTERN[i % len(PATTERN)]; i += 1
    for g in [want] + [x for x in "PNL" if x != want]:
        n, t = take(g, last)
        if n: out.append(n); last = t; break
print(",".join(out))
