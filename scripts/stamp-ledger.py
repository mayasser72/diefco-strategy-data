#!/usr/bin/env python3
"""يختم docs/origin-ledger.csv بأعمدة المزامنة قبل الكوميت.

synced_commit = كوميت الأب (اللي الملف ده متزامن معاه) — بيتقري بـ git rev-parse --short HEAD
synced_at     = وقت الختم UTC بصيغة ISO مع Z

الاستخدام (قبل كل كوميت فيه الـledger):
    python3 scripts/stamp-ledger.py && git commit ... && git push
"""
import csv, subprocess, datetime, sys

LEDGER = 'docs/origin-ledger.csv'

def parent_commit():
    return subprocess.check_output(['git', 'rev-parse', '--short', 'HEAD'], text=True).strip()

def main():
    commit = parent_commit()
    stamp = datetime.datetime.now(datetime.timezone.utc).strftime('%Y-%m-%dT%H:%M:%SZ')
    with open(LEDGER, encoding='utf-8', newline='') as f:
        rows = list(csv.reader(f))
    head, body = rows[0], rows[1:]
    for col in ('synced_at', 'synced_commit'):
        if col not in head:
            head.append(col)
    i_at, i_cm = head.index('synced_at'), head.index('synced_commit')
    for r in body:
        while len(r) < len(head):
            r.append('')
        r[i_at], r[i_cm] = stamp, commit
    with open(LEDGER, 'w', encoding='utf-8', newline='') as f:
        w = csv.writer(f)
        w.writerow(head)
        w.writerows(body)
    print(f'stamped {len(body)} rows · synced_commit={commit} · synced_at={stamp}')

if __name__ == '__main__':
    sys.exit(main())
