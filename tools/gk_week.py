"""상식 퀴즈 문제 은행 관리 (나이별 200문제, 매주 100문제 교체).

문제 은행: src/parts/51_gk_bank.js  (/*GKB-START*/ ~ /*GKB-END*/ 사이, 한 줄에 한 문제)
  항목 = [id, 들어온 주, 그림, 문제, 정답, [오답 3개], 풀이]
  나이(단계) 키: "7"=7살, "1"=1학년, "2"=2학년, "3"=3학년 (게임의 S.lv와 같음)
빠진 문제 기록: tools/gk/retired.json  (다시 쓰지 않으려고 모아 둠)

사용법
  python3 tools/gk_week.py check            은행 검사, 나이별 개수·주 번호 보기
  python3 tools/gk_week.py taken > 파일      지금 문제 + 빠진 문제 전부(새 문제 쓸 때 겹치지 않게)
  python3 tools/gk_week.py add 새문제.json   나이별로 가장 오래된 N개 빼고 새 N개 넣기 (N = 새 문제 수, 보통 100)
      새문제.json = {"7":[{"e":"🐄","q":"…?","a":"정답","w":["오답1","오답2","오답3"],"ex":"풀이"}, …], "1":[…], "2":[…], "3":[…]}
  python3 tools/gk_week.py add 새문제.json --dry   검사만 하고 저장 안 함
add가 끝나면 src/index.html도 parts에서 다시 만들어요.
"""
import json, pathlib, sys, re
R = pathlib.Path(__file__).resolve().parent.parent
BANK = R / 'src' / 'parts' / '51_gk_bank.js'
RET = R / 'tools' / 'gk' / 'retired.json'
LV = ['7', '1', '2', '3']
SIZE = 200
HEAD = ('/* 상식 퀴즈 문제 은행: tools/gk_week.py로 관리해요 (직접 고치지 않기). 나이별 200문제, 매주 가장 오래된 100문제를 빼고 새 100문제를 넣어요.\n'
        '   항목 = [id, 들어온 주, 그림, 문제, 정답, [오답 3개], 풀이] */\n')

def norm(t): return re.sub(r'\s+', '', t)

def load():
    s = BANK.read_text()
    a = s.index('/*GKB-START*/') + len('/*GKB-START*/'); b = s.index('/*GKB-END*/')
    return json.loads(s[a:b])

def save(bank):
    out = [HEAD, 'const GKB=/*GKB-START*/{\n']
    for i, l in enumerate(LV):
        out.append(json.dumps(l) + ':[\n')
        out.append(',\n'.join(json.dumps(x, ensure_ascii=False, separators=(',', ':')) for x in bank[l]))
        out.append('\n]' + (',\n' if i < len(LV) - 1 else '\n'))
    out.append('}/*GKB-END*/;\n')
    BANK.write_text(''.join(out))

def retired():
    return json.loads(RET.read_text()) if RET.exists() else {l: [] for l in LV}

def item_problems(q, a, w, e, ex):
    p = []
    if not (isinstance(w, list) and len(w) == 3 and all(isinstance(x, str) and x.strip() for x in w)): p.append('오답은 3개')
    elif a in w or len(set(w)) != 3: p.append('정답이 오답에 있거나 오답이 겹침')
    if not q.strip().endswith('?'): p.append('문제가 ?로 안 끝남')
    for t in [q, a, ex, e] + (w if isinstance(w, list) else []):
        if any(c in str(t) for c in '<>&\\`'): p.append('쓰면 안 되는 글자(< > & \\ `)')
    if max(len(t) for t in [a] + (w if isinstance(w, list) else [])) > 24: p.append('보기가 24자 넘음')
    if not e.strip() or not ex.strip() or not a.strip(): p.append('그림·정답·풀이 빈칸')
    return p

def check(bank, quiet=False):
    bad = 0; ids = set()
    for l in LV:
        seen = set()
        for x in bank[l]:
            pid, wk, e, q, a, w, ex = x
            p = item_problems(q, a, w, e, ex)
            if pid in ids: p.append('id 겹침')
            if norm(q) in seen: p.append('같은 문제 있음')
            ids.add(pid); seen.add(norm(q))
            if p: bad += 1; print('문제', l, pid, p, q)
        if not quiet:
            wks = sorted({x[1] for x in bank[l]})
            print(f'{l}: {len(bank[l])}문제, 주 {wks}')
    return bad

def nextid(l, bank, ret):
    n = [int(x[0].split('-')[1]) for x in bank[l]] + [int(x[0].split('-')[1]) for x in ret.get(l, [])]
    return max(n or [0]) + 1

def add(path, dry):
    bank, ret = load(), retired()
    new = json.loads(pathlib.Path(path).read_text())
    week = max(x[1] for l in LV for x in bank[l]) + 1
    bad = 0
    for l in LV:
        items = new.get(l, [])
        taken = {norm(x[3]) for x in bank[l]} | {norm(x[3]) for x in ret.get(l, [])}
        mine = set()
        for i, x in enumerate(items):
            if set(x) != {'e', 'q', 'a', 'w', 'ex'}: print('문제', l, i, '항목 이름은 e,q,a,w,ex'); bad += 1; continue
            p = item_problems(x['q'], x['a'], x['w'], x['e'], x['ex'])
            if norm(x['q']) in taken: p.append('이미 쓴 문제(지금 또는 빠진 문제)')
            if norm(x['q']) in mine: p.append('새 문제끼리 겹침')
            mine.add(norm(x['q']))
            if p: bad += 1; print('문제', l, i, p, x['q'])
        if len(items) > SIZE: print('문제', l, '새 문제가', SIZE, '개보다 많음'); bad += 1
    if bad: print(f'고칠 것 {bad}개. 저장 안 함.'); return 1
    for l in LV:
        items = new.get(l, [])
        if not items: continue
        cur = sorted(bank[l], key=lambda x: (x[1], int(x[0].split('-')[1])))
        out = max(0, len(cur) + len(items) - SIZE)
        gone, keep = cur[:out], cur[out:]
        n = nextid(l, bank, ret)
        added = [[f'{l}-{n + i:04d}', week, x['e'], x['q'], x['a'], x['w'], x['ex']] for i, x in enumerate(items)]
        ret.setdefault(l, []).extend([[x[0], x[1], week, x[3], x[4]] for x in gone])
        bank[l] = keep + added
        print(f'{l}: {len(gone)}문제 빼고 {len(added)}문제 넣음 → {len(bank[l])}문제 (새 주 {week})')
    if check(bank, quiet=True): print('검사 실패. 저장 안 함.'); return 1
    if dry: print('--dry: 저장 안 함'); return 0
    save(bank); RET.parent.mkdir(parents=True, exist_ok=True)
    RET.write_text(json.dumps(ret, ensure_ascii=False, indent=0))
    build(); print('저장함. 다음: git diff 확인 → 작업용 올리기(tools/mkwork.py) → 확인받고 tools/mkweb.py')
    return 0

def build():
    parts = sorted(p for p in (R / 'src' / 'parts').glob('*') if p.is_file())
    (R / 'src' / 'index.html').write_text(''.join(p.read_text() for p in parts))
    print('src/index.html 다시 만듦 (parts', len(parts), '개)')

if __name__ == '__main__':
    a = sys.argv[1:]
    if not a or a[0] not in ('check', 'taken', 'add'): print(__doc__); sys.exit(1)
    if a[0] == 'check': sys.exit(1 if check(load()) else 0)
    if a[0] == 'taken':
        b, r = load(), retired()
        for l in LV:
            for x in b[l]: print(f'[{l}] {x[3]} → {x[4]}')
            for x in r.get(l, []): print(f'[{l}] {x[3]} → {x[4]} (빠짐)')
        sys.exit(0)
    sys.exit(add(a[1], '--dry' in a))
