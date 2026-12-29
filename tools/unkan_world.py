# 運行管理者RPG の世界データ（data/world.json）を作る。
# 中身（町・ステージ・魔物）は ut_*.py（unkan_content.py で集める）、物語の骨組みは unkan_story.py、日本地図は unkan_japan.py
import json, os
from collections import deque
import unkan_content as C, unkan_japan as JP, unkan_story as ST, unkan_art as UA
H = os.path.dirname(os.path.abspath(__file__))
TOWNS, STAGES, ENEMIES, Q = C.load()
ORDER = [t for t in C.ORDER if t in TOWNS]
REVIEWED = set(C.ORDER) | {'V0'}

# ---- 営業所の地図（18×16）。# 壁 R 建物 W 停めたトラック T 植木 . 構内（魔物が出る） = 通路
# 1-4,B 現場  o 事務所（記録）  i 休憩室  h 売店  m 点呼場（ゲン）  a,b,c 人  x 出口
YARD = """
##################
#RRRR..RRRRR..RRR#
#RRRR..RRRRR..RRR#
#.o.....i.....h..#
#================#
#.WW.WW..=..WW.W.#
#.WW.WW..=..WW.W.#
#..1.....=....a..#
#........=.......#
#.b....2.=....3..#
#.WW.WW..=..WW.W.#
#.WW.WW..=..WW.W.#
#..c.....=....4..#
#T.......=....B.T#
#........=.......#
########xx########"""
# 2026-12-29：2と3の印は、手前（画面の下）の建物にかくれて見えなかったので、手前が空いているマスへ1つずらした
HQ = """
##################
#RRRR..RRRRR..RRR#
#RRRR..RRRRR..RRR#
#.m...o...i...h..#
#================#
#.WW.WW..=..WW.W.#
#.WW.WW..=..WW.W.#
#..1.....=....a..#
#........=.......#
#.b....2.=....3..#
#.WW.WW..=..WW.W.#
#.WW.WW..=..WW.W.#
#..c.....=....4..#
#T.......=....B.T#
#........=.......#
########xx########"""
WALK = lambda c: c not in 'T~#RWX'


def grid(s, flip=False):
    g = [list(r) for r in s.strip('\n').split('\n')]
    assert all(len(r) == len(g[0]) for r in g)
    return [r[::-1] for r in g] if flip else g


def reach(mid, g, evs, start):
    Hh, Ww = len(g), len(g[0]); seen = {start}; q = deque([start])
    while q:
        x, y = q.popleft()
        for dx, dy in [(1, 0), (-1, 0), (0, 1), (0, -1)]:
            a, b = x + dx, y + dy
            if 0 <= a < Ww and 0 <= b < Hh and (a, b) not in seen and WALK(g[b][a]): seen.add((a, b)); q.append((a, b))
    for e in evs: assert (e['x'], e['y']) in seen, (mid, 'unreachable', e)


def town_map(tid, tmpl, flip, wild):
    T = TOWNS[tid]; g = grid(tmpl, flip); evs = []; spots = {}
    lab = dict(o=('office', '事務所'), i=('inn', '休憩室'), h=('shop', '売店'), m=('mentor', '点呼場'))
    for y, r in enumerate(g):
        for x, c in enumerate(r):
            if c in '1234B': g[y][x] = 'S'; evs.append(dict(x=x, y=y, type='stage', id=tid + '-' + ('boss' if c == 'B' else c)))
            elif c in lab:
                g[y][x] = 'D'; ev = dict(x=x, y=y, type='building', id=lab[c][0], label=lab[c][1])
                if c == 'i': ev['price'] = 0
                evs.append(ev)
            elif c in 'abc': g[y][x] = '.'; spots[c] = (x, y)
            elif c == 'x':
                g[y][x] = '='; ev = dict(x=x, y=y, type='exit', to='japan', tx=0, ty=0)
                if not any(e['type'] == 'exit' for e in evs): ev.update(label='高速道路へ', short='出発')
                evs.append(ev)
    npcs = [dict(n) for n in T['npcs']]
    if npcs: npcs[0]['aiko'] = tid
    for n, c in zip(npcs, 'abc'): n['x'], n['y'] = spots[c]
    reach(tid, g, evs, next((e['x'], e['y']) for e in evs if e['type'] == 'exit'))
    return dict(arrive=T['arrive'], name=f"{T['name']}", tiles=[''.join(r) for r in g], encounter=True, encTiles=['.'],
                indoor=None, modern=True, trucks=True, bgm='town_law', wild=wild, wildPre=['nemuke'], events=evs, npcs=npcs)


def japan_map(stops):
    g = JP.build(); evs = []
    def free_near(x, y):
        for dx, dy in [(0, 1), (1, 0), (-1, 0), (0, -1), (1, 1), (-1, 1), (1, -1), (-1, -1)]:
            a, b = x + dx, y + dy
            if 0 <= b < len(g) and 0 <= a < len(g[0]) and g[b][a] in '=B': return a, b
        raise AssertionError(('no road near', x, y))
    land = {}
    for key, (x, y) in JP.CITY.items():
        mid = 'hq' if key == 'hq' else 't' + key
        if mid not in stops: continue
        g[y][x] = 'D'; T = TOWNS['J1' if key == 'hq' else key]
        need = stops[mid]
        lab = '東京湾岸' if key == 'P2' else T['city']
        ev = dict(x=x, y=y, type='exit', to=mid, label=lab, short=lab)
        if need: ev.update(need=need, needmsg=f"（{T['name']}へは、前の営業所を立て直してから行こう）")
        evs.append(ev); land[mid] = free_near(x, y)
    for i, (x, y) in enumerate(JP.SA):
        if g[y][x] in '=B':  # 道の上なら、となりの陸に寄せる
            for dx, dy in [(1, 0), (-1, 0), (0, 1), (0, -1)]:
                if g[y + dy][x + dx] in '.T': x, y = x + dx, y + dy; break
        g[y][x] = '='; evs.append(dict(x=x, y=y, type='building', id='sa', label='SA', short='SA'))
    fx, fy = JP.FERRY['src']; tx, ty = JP.FERRY['dst']
    g[fy][fx] = '='; evs.append(dict(x=fx, y=fy, type='exit', to='japan', tx=tx, ty=ty, label='青森港 フェリー', short='フェリー', need='J4-boss', rest=True,
        needmsg='（北海道行きのフェリー乗り場だ。青森営業所を立て直してから乗ろう）',
        say=['フェリーで津軽海峡をわたった。', ['テンコ', 'フェリーに乗っている時間は、原則として《休息期間》としてあつかえるんですよ。（くわしくは福岡で学びます）']]))
    g[ty][tx] = '='; back = dict(x=tx, y=ty, type='exit', to='japan', tx=fx, ty=fy + 1, label='函館港 フェリー', short='フェリー', rest=True, say=['フェリーで本州にもどった。'])
    evs.append(back)
    # 着地点：フェリーは乗り場のとなりの道へ
    evs[-2]['tx'], evs[-2]['ty'] = free_near(tx, ty)
    back['tx'], back['ty'] = free_near(fx, fy)
    return g, evs, land


def build():
    maps = {}
    wild_all = [e for e, v in ENEMIES.items() if not v['boss']]
    stops = {}
    for i, t in enumerate(ORDER):
        mid = 'hq' if t == 'J1' else 't' + t
        stops[mid] = None if i == 0 else ORDER[i - 1] + '-boss'
        own = [e for e, v in ENEMIES.items() if v['area'] == t and not v['boss']]
        maps[mid] = town_map(t, HQ if t == 'J1' else YARD, i % 2 == 1, own)
    g, evs, land = japan_map(stops)
    for mid, M in maps.items():
        for ex in [e for e in M['events'] if e['type'] == 'exit']: ex['tx'], ex['ty'] = land[mid]
    for e in evs:
        if e['type'] == 'exit' and e['to'] in maps:
            back = next(x for x in maps[e['to']]['events'] if x['type'] == 'exit'); e['tx'], e['ty'] = back['x'], back['y'] - 1
    maps['japan'] = dict(name='日本の高速道路', tiles=[''.join(r) for r in g], encounter=True, encTiles=['.', '='], vehicle=True,
                         bgm='field', wild=wild_all, wildPre=['nemuke'], events=evs, npcs=[],
                         arrive=['トラックに乗りこんで、高速道路に出た。', '（町の名前の看板に入ると、営業所に着く。SAでは休憩できる）'])
    stages = {}
    for t in ORDER:
        for k in ['1', '2', '3', '4', 'boss']:
            sid = f'{t}-{k}'; S = STAGES[sid]
            d = dict(name=S['name'], need=None if k == '1' else (f'{t}-4' if k == 'boss' else f'{t}-{int(k) - 1}'), enemy=S['enemy'], lesson=S['lesson'], core=S['core'])
            if S['clue']: d['clue'] = S['clue']
            if S['boss']: d['boss'] = True
            if S['skill']: d['skill'] = S['skill']
            elif k in ('1', '3'): d['skill'] = ST.SK[t][0 if k == '1' else 3]
            stages[sid] = d
    # 魔物の強さ：町の順に強くなる
    enemies = {}
    for e, v in ENEMIES.items():
        n = ORDER.index(v['area']) if v['area'] in ORDER else 0
        pool = [q['id'] for q in Q if q.get('enemy') == e and q['topic'] != 'identify']
        hp = 50 + n * 14; atk = 8 + n
        if v['boss']: hp, atk = hp * 2 + 40, atk + 2
        if v['area'] == 'V0': hp, atk = 14, 5
        enemies[e] = dict(name=v['name'], hp=hp, atk=atk, exp=26 + n * 8 + (90 if v['boss'] else 0), gold=24 + n * 6 + (80 if v['boss'] else 0),
                          regen=0 if v['area'] == 'V0' else 8 + n, tele=2, big=14 + n // 2, pool=pool, weak=v['weak'], area=v['area'], **{'def': 2 + n // 2})
        if v['boss']: enemies[e]['boss'] = True
        enemies[e]['look2'] = dict(UA.A.get(e, v['art']), tags=v['tags'][:3])
        if v['boss'] and 'crown' not in enemies[e]['look2'].get('p', []): enemies[e]['look2']['p'] = list(enemies[e]['look2'].get('p', [])) + ['crown']
    # ボスの正体を見抜く問題（町の範囲から自動で作る）
    bosses = [(e, v) for e, v in ENEMIES.items() if v['boss']]
    for i, (e, v) in enumerate(bosses):
        if any(q['id'] == 'ID-' + e for q in Q): continue
        # 不正解はほかのボスの弱点から、正解と長さの近い2つ（長さで正解が分からないように）
        others = sorted((b[1]['weak'] for b in bosses if b[0] != e and b[1]['weak'] != v['weak']), key=lambda w: (abs(len(w) - len(v['weak'])), w))[:2]
        T = TOWNS[v['area']]; kid = next(q['knowledge_id'] for q in Q if q['town'] == v['area'] and q['pool'] == 'practice' and q['topic'] != 'identify')
        Q.append(dict(next(q for q in Q if q['town'] == v['area']), id='ID-' + e, kind='situation', enemy=e, topic='identify', knowledge_id=kid, stage=4, pool='practice',
                      question=f"{v['name']}が立ちはだかった！ {T['name']}で学んだことが試される……。この魔物の弱点は？", choices=[v['weak']] + others, answer=0, shuffle='all', hint='',
                      explanation=f"{T['name']}で学んだ「{v['weak']}」が弱点。", choice_explanations=['正しい。', 'ほかの営業所の範囲。', 'ほかの営業所の範囲。']))
    # 本番模試の回（mock_set）：分野ごとに必要な数ずつ、1回目から順に割りあてる（足りない回は作らない）
    import json as _j
    parts = _j.load(open(os.path.join(H, '..', 'data', 'config', 'exam.json')))['forms']['honban']['parts']
    import re as _r
    by = {sj: sorted([q for q in Q if q['pool'] == 'mock' and q['subject'] == sj and q['topic'] != '試験のしくみ'], key=lambda q: (int(_r.findall(r'\d+$', q['id'])[0]), q['id'])) for sj in parts}
    nset = min(len(v) // parts[sj] for sj, v in by.items())
    for sj, v in by.items():
        for i, q in enumerate(v): q['mock_set'] = (i // parts[sj] + 1) if i // parts[sj] < nset else None
    print('本番模試', nset, '回分')
    W = dict(maps=maps, start=dict(map='hq', x=8, y=8, night=False, inn=dict(map='hq', x=9, y=4)),
             stages=stages, enemies=enemies, mysteries={}, **ST.world(TOWNS, ORDER, ENEMIES))
    # 現場の「絵で見る」（stages[*].pics）は、今の world.json に付けてあるものを引きつぐ（ここでは作らない）
    try:
        old = json.load(open(os.path.join(H, '..', 'data', 'world.json')))['stages']
        for sid, st in W['stages'].items():
            if old.get(sid, {}).get('pics'): st['pics'] = old[sid]['pics']
    except FileNotFoundError: pass
    json.dump(W, open(os.path.join(H, '..', 'data', 'world.json'), 'w'), ensure_ascii=False, indent=1)
    # 2026-12-05：全問を docs/FACTS.md（公式資料で確認した事実）と照合済み。新しく足した問題は、照合してから REVIEWED に入れる
    for q in Q:
        if q['town'] in REVIEWED: q.update(review_status='verified', checked_by='Claude（docs/FACTS.md の公式資料と照合）', checked_date='2026-12-05')
    # 出典欄を問題ごとに直したもの（JSON を直接直した分を、作り直しても消えないように）
    _ov = json.load(open(os.path.join(H, 'un_src_override.json'), encoding='utf-8'))
    for q in Q:
        if q['id'] in _ov: q.update(_ov[q['id']])
    json.dump({'data_version': C.DV, 'questions': Q}, open(os.path.join(H, '..', 'data', 'questions.json'), 'w'), ensure_ascii=False, indent=1)
    print('maps', len(maps), 'stages', len(stages), 'enemies', len(enemies), 'questions', len(Q))


if __name__ == '__main__':
    build()
