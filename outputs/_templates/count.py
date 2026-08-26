# -*- coding: utf-8 -*-
"""자소서 본문 글자 수 계측.
사용: python outputs/_templates/count.py <파일...>
파일 내 <!-- BODY-START --> ~ <!-- BODY-END --> 사이만 센다.
(주의: Git Bash의 `wc -m`은 이 환경에서 바이트를 세므로 쓰지 말 것)
"""
import sys, re, io

try:
    sys.stdout.reconfigure(encoding="utf-8")
except Exception:
    pass

for path in sys.argv[1:]:
    text = io.open(path, encoding="utf-8").read()
    m = re.search(r"<!--\s*BODY-START\s*-->(.*?)<!--\s*BODY-END\s*-->", text, re.S)
    if not m:
        print("%s  ->  BODY 마커 없음" % path); continue
    body = m.group(1).strip()
    inc = len(body)
    exc = len(re.sub(r"\s", "", body))
    print("%s\n   공백포함 %d자 / 공백제외 %d자 / 문단 %d개"
          % (path, inc, exc, len([p for p in body.split("\n\n") if p.strip()])))
