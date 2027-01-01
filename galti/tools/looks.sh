cd /tmp/w; for n in "$@"; do J=${J:-2} TILE=13 node src/sheet.js $n 200 auto /tmp/ck/s_$n.jpg > /tmp/ck/s_$n.log 2>&1; grep -E "^C|FRAME|^E" /tmp/ck/s_$n.log | sed "s/^/$n /"; done
