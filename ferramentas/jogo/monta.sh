cd /home/claude/liu; python3 v34.py >/dev/null; for v in 35 36 37 38 39 40 41 42 43 44 45 46 47 48 49; do python3 v$v.py; done; python3 pack.py; (cd ../app; python3 app.py)
