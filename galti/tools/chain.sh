while pgrep -f "make.sh jawab" >/dev/null; do sleep 3; done
for n in body gd exit conference; do /tmp/g/make.sh $n > /tmp/g/$n.log 2>&1 || echo "FAIL $n"; done
