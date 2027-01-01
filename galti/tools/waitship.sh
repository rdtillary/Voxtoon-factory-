# waitship.sh N NAME MSG : waits (max 9.5 min) for the reel, then ships it
for i in $(seq 190); do grep -q "^DONE" /tmp/g/$2.log 2>/dev/null && break; sleep 3; done
grep -q "^DONE" /tmp/g/$2.log || { echo "$2 not yet: $(ls /tmp/g/f_$2 2>/dev/null | wc -l)"; exit; }
bash /tmp/g/look.sh $2; /tmp/g/ship.sh $1 $2 "$3" | head -1; rm -rf /tmp/g/f_$2
