"""Balance simulator for the breeder mode (rules copied from src/parts/30_breeder.js & 60_boosters.js).
A simulated kid plays one session a day. Time inside a session is in real minutes; between sessions eggs
ripen and babies grow (timestamps, like the real game).

Strategies
  smart : knows every hidden gene, always picks the pair most likely to give a new morph (fastest possible)
  kid   : knows only visible genes + discovered hets, picks a pair that the in-game prediction says could
          give a new morph, otherwise a random pair (closer to a 7~8 year old)
"""
import random, math, statistics, sys

MIN = 1
RT = {1: 5, 2: 15, 3: 30, 4: 60, 5: 120, 6: 150}
PRICE = {1: 10, 2: 30, 3: 60, 4: 120, 5: 250, 6: 300}
TEMPS = {27: (1.4, .9), 29: (1, .5), 31: (.8, .15)}
TCAP, TMAX, TPRICE, INCP = 4, 6, [50, 80, 120, 150, 180], [60, 100, 150]
SD = 9
MO = {'normal': 1, 'hypo': 2, 'tang': 2, 'snow': 2, 'superhypo': 3, 'supertang': 3, 'albino': 3, 'blizzard': 3, 'pattern': 3, 'eclipse': 3,
      'supersnow': 4, 'snowalb': 4, 'tangelo': 4, 'patalb': 4, 'snowecl': 4, 'blazing': 4, 'raptor': 4, 'ssalb': 5, 'totalecl': 5, 'diablo': 5, 'sunglow': 5, 'ember': 5, 'sraptor': 5,
      'rainbow': 6, 'cloud': 6, 'heart': 6, 'star': 6, 'rudolph': 6, 'santa': 6, 'xtree': 6, 'candy': 6}
REAL = [k for k, r in MO.items() if r < 6]
XM = ['rudolph', 'santa', 'xtree', 'candy']
WHITE = ['snow', 'supersnow', 'blizzard', 'snowalb', 'snowecl', 'ssalb', 'totalecl', 'blazing', 'diablo', 'sraptor']
LOCI = ['a', 'b', 'p', 'e', 's']
MALES = [{'oc': 52, 'b': 1}, {'a': 2, 'e': 1}, {'s': 1, 'p': 1}]
KG = {'normal': {'hc': 12}, 'tangerine': {'oc': 55}, 'albino': {'a': 2}, 'macksnow': {'s': 1}}
SHOPP = [({'hc': 62}, []), ({'oc': 52}, []), ({'s': 1}, []), ({'b': 2}, []), ({'p': 2}, []), ({'e': 2}, []), ({'a': 2}, []), ({'a': 1}, ['a']), ({'e': 1}, ['e']),
         ({'b': 1}, ['b']), ({'p': 1}, ['p']), ({'hc': 88}, []), ({'oc': 70}, []), ({'oc': 35}, []), ({'a': 2, 'b': 1}, ['b']), ({'a': 2, 'e': 1}, ['e']),
         ({'a': 2, 'p': 1}, ['p']), ({'b': 2, 'a': 1}, ['a']), ({'e': 2, 'a': 1}, ['a']), ({'e': 2, 'b': 1}, ['b']), ({'s': 1, 'a': 1}, ['a']), ({'s': 1, 'e': 1}, ['e'])]

def G0(**k):
    g = dict(a=0, b=0, p=0, e=0, s=0, oc=0, hc=0, fan=None); g.update(k); return g

def pheno(g):
    if g.get('fan'): return g['fan']
    A, B, P, E, S, T = g['a'] == 2, g['b'] == 2, g['p'] == 2, g['e'] == 2, g['s'], g['oc'] >= 45
    if A and B and E: return 'diablo'
    if S == 2 and A and E: return 'sraptor'
    if S == 2 and E: return 'totalecl'
    if S == 2 and A: return 'ssalb'
    if A and P and E: return 'ember'
    if A and B: return 'blazing'
    if A and E: return 'raptor'
    if A and P: return 'patalb'
    if A and T and g['hc'] >= 85: return 'sunglow'
    if A and S == 1: return 'snowalb'
    if A and T: return 'tangelo'
    if S == 1 and E: return 'snowecl'
    if S == 2: return 'supersnow'
    if A: return 'albino'
    if B: return 'blizzard'
    if P: return 'pattern'
    if E: return 'eclipse'
    if S == 1: return 'snow'
    if g['oc'] >= 80: return 'supertang'
    if T: return 'tang'
    if g['hc'] >= 85: return 'superhypo'
    if g['hc'] >= 50: return 'hypo'
    return 'normal'

rk = lambda g: MO[pheno(g)]
def passg(x): return 1 if x == 2 else (1 if random.random() < .5 else 0) if x == 1 else 0
def qk(x, y): return 0 if x + y == 0 else max(0, min(100, round((x + y) / 2 + random.gauss(0, SD))))
def cross(f, m):
    c = G0(); [c.__setitem__(k, passg(f[k]) + passg(m[k])) for k in LOCI]; c['oc'] = qk(f['oc'], m['oc']); c['hc'] = qk(f['hc'], m['hc']); return c

def fanC(F, M, st):
    o = []; pf, pm = pheno(F.g), pheno(M.g)
    if F.g.get('fan') == 'star' or M.g.get('fan') == 'star': o.append(('star', .3))
    elif rk(F.g) >= 3 and rk(M.g) >= 3: o.append(('star', .03))
    for k in ['rainbow', 'cloud', 'heart'] + XM:
        if pf == k or pm == k: o.append((k, .3))
    if pf in XM or pm in XM:
        ot = [k for k in XM if k not in (pf, pm)]; o += [(k, .1 / len(ot)) for k in ot]
    if pf in WHITE and pm in WHITE and not any(k == 'cloud' for k, _ in o): o.append(('cloud', .05))
    if any(x.pet and x.tame >= 80 for x in (F, M)) and not any(k == 'heart' for k, _ in o): o.append(('heart', .1))
    return o

class Gk:
    n = 0
    def __init__(s, g, sex, born, adult_at, kn=(), first=False, pet=False):
        Gk.n += 1; s.id = Gk.n; s.g = g; s.sex = sex; s.adult_at = adult_at; s.kn = set(kn); s.first = first; s.pet = pet; s.tame = 0
        s.gravid = None; s.rest = 0; s.mate = None
    def adult(s, t): return t >= s.adult_at

# ---------- offspring prediction (for choosing pairs) ----------
PD = {0: (1, 0), 1: (.5, .5), 2: (0, 1)}
def locd(x, y):
    a, b = PD[x], PD[y]; o = [0, 0, 0]
    for i in range(2):
        for j in range(2): o[i + j] += a[i] * b[j]
    return o
def Phi(x, mu): return .5 * (1 + math.erf((x - mu) / (SD * math.sqrt(2))))
def predict(f, m, known):
    """distribution over phenotypes; known=True uses true genes, else only visible+known hets"""
    def vis(x):
        g = dict(x.g)
        if not known:
            for k in 'abpe':
                if g[k] == 1 and k not in x.kn: g[k] = 0
        return g
    F, M = vis(f), vis(m); out = {}
    D = {k: locd(F[k], M[k]) for k in LOCI}
    mo, mh = (F['oc'] + M['oc']) / 2, (F['hc'] + M['hc']) / 2
    po = [(0, 1 - (1 - Phi(45, mo))), (50, (1 - Phi(45, mo)) - (1 - Phi(80, mo))), (85, 1 - Phi(80, mo))] if mo > 0 else [(0, 1)]
    ph = [(0, 1 - (1 - Phi(50, mh))), (60, (1 - Phi(50, mh)) - (1 - Phi(85, mh))), (90, 1 - Phi(85, mh))] if mh > 0 else [(0, 1)]
    for a in range(3):
        for b in range(3):
            for p_ in range(3):
                for e in range(3):
                    for s_ in range(3):
                        pr = D['a'][a] * D['b'][b] * D['p'][p_] * D['e'][e] * D['s'][s_]
                        if pr == 0: continue
                        for oc, q1 in po:
                            for hc, q2 in ph:
                                q = pr * q1 * q2
                                if q <= 0: continue
                                k = pheno(G0(a=a, b=b, p=p_, e=e, s=s_, oc=oc, hc=hc)); out[k] = out.get(k, 0) + q
    return out

REST = 3
RTX = {}
HELP = False   # 추천 게코 칸 + 분양 경고
def run(strategy='smart', minutes=45, december=False, days=120, quizzes=4, seed=None, first='normal', male=None):
    rnd = random.Random(seed); random.seed(seed)
    t = 0.0; DAY = 24 * 60
    coins = 30; tankN = 1; incUp = 0; dex = set(); eggs = []; lamps = 0; vits = 0
    g0 = G0(oc=10, hc=12); g0.update(KG[first]); fg = Gk(g0, 'f', 0, 0, first=True, pet=True)
    mi = rnd.randrange(3) if male is None else male
    mg = Gk(G0(**MALES[mi]), 'm', 0, 0)
    geckos = [fg, mg]; dex.add('normal'); dex.add(pheno(fg.g)); dex.add(pheno(mg.g))
    gifts = {'star': False, 'rb': False, 'xm': False}; hist = {}
    def add_dex(k):
        nonlocal coins
        if k in dex: return
        dex.add(k); coins += MO[k] * 10
    inc_cap = lambda: 4 + 2 * min(3, incUp)
    def value(g):
        r = rk(g.g); st = 1 if g.adult(t) else .55
        return max(1, round(PRICE[r] * (1 + (g.g['oc'] + g.g['hc']) / 200) * st))
    REQ = {'hypo': {'hc': 50}, 'superhypo': {'hc': 85}, 'tang': {'oc': 45}, 'supertang': {'oc': 80}, 'snow': {'s': 1}, 'supersnow': {'s': 2},
           'albino': {'a': 2}, 'blizzard': {'b': 2}, 'pattern': {'p': 2}, 'eclipse': {'e': 2}, 'snowalb': {'a': 2, 's': 1}, 'tangelo': {'a': 2, 'oc': 45},
           'patalb': {'a': 2, 'p': 2}, 'snowecl': {'s': 1, 'e': 2}, 'blazing': {'a': 2, 'b': 2}, 'raptor': {'a': 2, 'e': 2}, 'ssalb': {'a': 2, 's': 2},
           'totalecl': {'s': 2, 'e': 2}, 'diablo': {'a': 2, 'b': 2, 'e': 2}, 'sunglow': {'a': 2, 'hc': 85, 'oc': 45}, 'ember': {'a': 2, 'p': 2, 'e': 2}, 'sraptor': {'s': 2, 'a': 2, 'e': 2}}
    def need_score(g):
        sc = 0; gg = g.g
        for k, req in REQ.items():
            if k in dex: continue
            sc += sum(min(gg[l], v) / v for l, v in req.items()) / len(req) * (MO[k])
        if gg.get('fan') and gg['fan'] not in dex: sc += 4
        if gg.get('fan') in XM and any(x not in dex for x in XM): sc += 50
        # genes that are scarce in the whole collection are worth keeping
        need = {l for k, req in REQ.items() if k not in dex for l in req}
        for l in need:
            if l in ('oc', 'hc'):
                top = sorted((x.g[l] for x in geckos), reverse=True)[:3]
                if gg[l] >= (top[-1] if top else 0): sc += 3
            elif gg[l]:
                cp = sum(x.g[l] for x in geckos)
                sc += gg[l] * 12 / (1 + cp)
        return sc + (100 if g.first else 0) + (.5 if g.adult(t) else 0)
    def males(): return [g for g in geckos if g.sex == 'm']
    def free(): return tankN * TCAP - len(geckos)
    def make_room(for_male=False):
        nonlocal coins
        cands = [g for g in geckos if not g.first and g.gravid is None]
        am = [g for g in males() if g.adult(t)]
        if len(am) <= 1: cands = [g for g in cands if g not in am]
        if for_male and len(males()) >= tankN:
            ms = [g for g in cands if g.sex == 'm']
            if ms: cands = ms
        if HELP:
            miss = [k for k in REQ if k not in dex]
            def last(g):
                for k in miss:
                    for l in REQ[k]:
                        if l in ('oc', 'hc'): continue
                        if g.g[l] and sum(1 for x in geckos if x is not g and x.g[l]) < 2: return True
                return False
            c2 = [g for g in cands if not last(g)]
            if c2: cands = c2
        if not cands: return False
        v = min(cands, key=need_score); coins += value(v); geckos.remove(v); return True
    def spend():
        nonlocal coins, tankN, incUp
        while True:
            if incUp < 3 and coins >= INCP[incUp] + 20 and len(eggs) >= inc_cap() - 1: coins -= INCP[incUp]; incUp += 1; continue
            if tankN < TMAX and coins >= TPRICE[tankN - 1] + 20 and free() <= 1: coins -= TPRICE[tankN - 1]; tankN += 1; continue
            break
    def shop_day():
        nonlocal coins
        if HELP:
            g = rec_offer()
            if g:
                price = PRICE[MO[pheno(g)]] * 2 + 20
                fs_ = sum(1 for x in geckos if x.sex == 'f'); ms_ = len(geckos) - fs_
                sex = 'f' if fs_ <= ms_ else 'm'
                if coins >= price + 10 and (free() >= 1 or make_room(sex == 'm')) and not (sex == 'm' and len(males()) >= tankN):
                    coins -= price; geckos.append(Gk(g, sex, t, t)); add_dex(pheno(g))
        for _ in range(4):   # first list + up to 3 refreshes
            for g, kn in rnd.sample(SHOPP, 3):
                gg = G0(**g); gg['oc'] = gg['oc'] or rnd.randint(0, 25); gg['hc'] = gg['hc'] or rnd.randint(0, 25)
                k = pheno(gg); price = PRICE[MO[k]] * 2 + (20 if kn else 0)
                cand = Gk(gg, 'f', t, t)
                worst = min((x for x in geckos if not x.first), key=need_score, default=None)
                useful = k not in dex or (strategy == 'smart' and worst is not None and need_score(cand) > need_score(worst) + .5)
                if useful and coins >= price + 10:
                    sex = 'f' if rnd.random() < .5 else 'm'
                    if free() < 1 and not make_room(sex == 'm'): continue
                    if sex == 'm' and len(males()) >= tankN: continue
                    coins -= price; geckos.append(Gk(gg, sex, t, t, kn)); add_dex(k)
    def rec_offer():
        miss = sorted([k for k in REQ if k not in dex], key=lambda k: MO[k])
        if not miss: return None
        k = miss[0]; q = REQ[k]; g = G0(); vis = False
        for l, v in q.items():
            if l in ('oc', 'hc'): g[l] = {50: 44, 85: 76, 45: 41, 80: 72}[v]
            elif l == 's': g['s'] = 1
            elif not vis and len(q) > 1: g[l] = 2; vis = True
            else: g[l] = 1
        if len(q) == 1 and list(q)[0] in 'abpe': g[list(q)[0]] = 1
        while pheno(g) == k:
            l = next((l for l in q if g.get(l) == 2), None)
            if not l: break
            g[l] = 1
        return g
    def best_pair(fs, ms):
        if strategy == 'kid' and rnd.random() < .35:
            return rnd.choice(fs), rnd.choice(ms)
        best, bs = None, -1
        for f in fs:
            for m in ms:
                d = predict(f, m, strategy == 'smart')
                sc = sum(p * (MO[k] + 2) for k, p in d.items() if k not in dex)
                sc += sum(p * 5 for k, p in fanC(f, m, None) if k not in dex)
                if sc > bs: bs, best = sc, (f, m)
        return best
    def lay(f):
        T = rnd.choice([27, 29, 29, 31])
        fac, fem = TEMPS[T]
        for _ in range(2):
            g = cross(f.g, f.mate.g)
            for k, p in fanC(f, f.mate, None):
                if k in XM and not december and k not in [pheno(f.g), pheno(f.mate.g)]: continue
                if rnd.random() < p: g['fan'] = k; break
            kn = {k for k in 'abpe' if g[k] == 1 and (f.g[k] == 2 or f.mate.g[k] == 2)}
            eggs.append({'g': g, 'kn': kn, 'sex': 'f' if rnd.random() < fem else 'm', 'ready': t + RT[rk(g)] * RTX.get(rk(g), 1) * fac})
        f.gravid = None; f.rest = t + REST
    def hatch_ready(session):
        nonlocal lamps, vits
        for e in sorted([e for e in eggs if e['ready'] <= t], key=lambda e: -MO[pheno(e['g'])]):
            k = pheno(e['g'])
            if free() < 1:
                if not make_room(False): continue
                if free() < 1: continue
            eggs.remove(e); r = MO[k]
            g = Gk(e['g'], e['sex'], t, t + RT[r] * RTX.get(r, 1) * 2, e['kn']); geckos.append(g); add_dex(k)
            # reveal hets of parents is ignored (small effect)
            if vits > 0 and r >= 4: vits -= 1; g.adult_at = t + (g.adult_at - t) / 2
    day = 0
    while day < days:
        day += 1
        start = day * DAY + 17 * 60       # session at 17:00
        t = start
        # gifts / events at session start
        real = len([k for k in dex if MO[k] < 6])
        if real >= 10 and not gifts['star'] and len(eggs) < inc_cap(): gifts['star'] = True; eggs.append({'g': G0(fan='star', oc=rnd.randint(0, 40), hc=rnd.randint(0, 40)), 'kn': set(), 'sex': rnd.choice('fm'), 'ready': t + RT[6]})
        if real >= 15 and not gifts['rb'] and len(eggs) < inc_cap(): gifts['rb'] = True; eggs.append({'g': G0(fan='rainbow', oc=rnd.randint(0, 40), hc=rnd.randint(0, 40)), 'kn': set(), 'sex': rnd.choice('fm'), 'ready': t + RT[6]})
        if december and not gifts['xm'] and len(eggs) < inc_cap(): gifts['xm'] = True; eggs.append({'g': G0(fan=rnd.choice(XM)), 'kn': set(), 'sex': rnd.choice('fm'), 'ready': t + RT[3]})
        fg.tame = min(100, fg.tame + 20)
        lamps += quizzes // 2; vits += quizzes - quizzes // 2
        shop_day(); spend()
        end = start + minutes; t += 5        # chores, feeding
        while t < end:
            hatch_ready(True)
            for f in [g for g in geckos if g.gravid is not None and g.gravid <= t]: lay(f)
            fs = [g for g in geckos if g.sex == 'f' and g.adult(t) and g.gravid is None and g.rest <= t]
            ms = [g for g in geckos if g.sex == 'm' and g.adult(t)]
            if fs and ms and inc_cap() - len(eggs) >= 2:
                f, m = best_pair(fs, ms); f.gravid = t + 1; f.mate = m; t += 1   # pairing takes ~1 min of the kid's time
            if lamps and eggs:
                e = max(eggs, key=lambda e: e['ready'])
                if e['ready'] - t > 20: lamps -= 1; e['ready'] = t + (e['ready'] - t) / 2
            spend(); t += 1
        while len(males()) > tankN and make_room(True): pass
        hist[day] = (len([k for k in dex if MO[k] < 6]), len(dex))
        if len(dex) == len(MO) or (not december and len(dex) == len(MO) - 4): break
    hist['miss'] = [k for k in MO if k not in dex]; hist['end'] = dict(coins=coins, tanks=tankN, inc=inc_cap(), n=len(geckos))
    return hist

def first_day(hist, cond):
    for d in sorted(k for k in hist if isinstance(k, int)):
        if cond(*hist[d]): return d
    return None

if __name__ == '__main__':
    N = int(sys.argv[1]) if len(sys.argv) > 1 else 30
    print('하루 한 번 놀이, 하루 퀴즈 4번(부스터 4개). 숫자 = 그 목표까지 걸린 날 (중간값 · 빠른 10% ~ 느린 10%)')
    for strat in ['smart', 'kid']:
        for mins in [20, 45, 90]:
            for dec in [False, True]:
                res = {'10': [], '15': [], '20': [], 'all': []}
                for i in range(N):
                    h = run(strat, mins, dec, seed=i * 7 + mins)
                    res['10'].append(first_day(h, lambda r, a: r >= 10) or 999)
                    res['15'].append(first_day(h, lambda r, a: r >= 15) or 999)
                    res['20'].append(first_day(h, lambda r, a: r >= 20) or 999)
                    res['all'].append(first_day(h, lambda r, a: a >= (28 if dec else 24)) or 999)
                def f(v):
                    v = sorted(v); q = lambda p: v[min(len(v) - 1, int(p * len(v)))]
                    s = lambda x: '없음' if x >= 999 else str(x)
                    return f'{s(statistics.median(v)):>4} ({s(q(.1))}~{s(q(.9))})'
                print(f"{strat:5} {mins:3}분 {'12월' if dec else '평소'} | 진짜10 {f(res['10'])} | 진짜15 {f(res['15'])} | 진짜20 {f(res['20'])} | 전부 {f(res['all'])}")
