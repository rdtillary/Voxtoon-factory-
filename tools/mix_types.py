"""Order reels so their types alternate (info, drama, test, comedy...), oldest batch first within a type.
python tools/mix_types.py r1,r2,...  -> prints the same names, interleaved by `type:` in each reel.yaml (no type = story)."""
import sys, yaml
names = [n.strip() for n in sys.argv[1].split(",") if n.strip() and not n.strip().startswith("_")]
groups = {}
for n in names:
    try: t = (yaml.safe_load(open(f"reels/{n}/reel.yaml", encoding="utf-8")) or {}).get("type") or "story"
    except Exception: t = "story"
    groups.setdefault(t, []).append(n)
out, i = [], 0
while any(groups.values()):
    for t in sorted(groups):
        if i < len(groups[t]): out.append(groups[t][i])
    i += 1
    if all(i >= len(g) for g in groups.values()): break
print(",".join(out))
