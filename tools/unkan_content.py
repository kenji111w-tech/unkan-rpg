# 運行管理者RPGの中身（町・ステージ・魔物・問題）を、町ごとのファイル tools/ut_*.py から集める。
# 町ファイルは下の関数（TOWN / STAGE / ENEMY / m5 / sit / ident / mock）だけを呼ぶ。
import os, glob, json
H = os.path.dirname(os.path.abspath(__file__))
DV = '2026.12.04-proto'
TOWNS, STAGES, ENEMIES, Q, AIKO_L = {}, {}, {}, [], []
ORDER = ['J1', 'J2', 'J3', 'J4', 'J5', 'S1', 'S2', 'D1', 'D2', 'D3', 'R1', 'R2', 'R3', 'P1', 'P2']
SUBJ = dict(J='貨物自動車運送事業法', S='道路運送車両法', D='道路交通法', R='労働基準法', P='実務上の知識及び能力', V='導入')
SRC = {
    'JIGYO': ('貨物自動車運送事業法（e-Gov法令検索）', 'https://laws.e-gov.go.jp/law/401AC0000000083'),
    'ANZEN': ('貨物自動車運送事業輸送安全規則（e-Gov法令検索）', 'https://laws.e-gov.go.jp/law/402M50000800022'),
    'JIKO': ('自動車事故報告規則（e-Gov法令検索）', 'https://laws.e-gov.go.jp/law/326M50000800104'),
    'SHARYO': ('道路運送車両法（e-Gov法令検索）', 'https://laws.e-gov.go.jp/law/326AC0000000185'),
    'HOAN': ('道路運送車両の保安基準（e-Gov法令検索）', 'https://laws.e-gov.go.jp/law/326M50000800067'),
    'DOKO': ('道路交通法（e-Gov法令検索）', 'https://laws.e-gov.go.jp/law/335AC0000000105'),
    'ROKI': ('労働基準法（e-Gov法令検索）', 'https://laws.e-gov.go.jp/law/322AC0000000049'),
    'KAIZEN': ('自動車運転者の労働時間等の改善のための基準（厚生労働省）', 'https://www.mhlw.go.jp/stf/seisakunitsuite/bunya/0000193619.html'),
    'SHIDO': ('貨物自動車運送事業者が事業用自動車の運転者に対して行う指導及び監督の指針（国土交通省）', 'https://www.mlit.go.jp/jidosha/jidosha_tk2_000009.html'),
    'JITSUMU': ('運行管理者試験 出題分野：実務上の知識及び能力（運行管理者試験センター）', 'https://www.unkan.or.jp/'),
    'EXAM': ('運行管理者試験の案内（運行管理者試験センター）', 'https://www.unkan.or.jp/'),
}
_cur = {'town': None}

def TOWN(tid, name, city, region, arrive, npcs, speaker, boss_after, intro=None):
    """tid: 'J1' など。name: 営業所の名前。city: 都市名。region: 地方名。arrive: 着いたときの文（リスト）。
    npcs: [dict(look='villager'|'villager2'|'child', talk=[...])] を3人。speaker: その町で教える人の名前。
    boss_after: ボスを倒したあとの文（リスト。文字列か [話す人, せりふ]）。"""
    _cur['town'] = tid
    TOWNS[tid] = dict(id=tid, name=name, city=city, region=region, arrive=arrive, npcs=npcs, speaker=speaker, boss_after=boss_after, intro=intro or [])

def STAGE(sid, name, enemy, lesson, core=None, clue=None, boss=False, skill=None):
    """sid: 'J1-1'〜'J1-4'、ボスは 'J1-boss'。lesson: 教える文（[話す人, せりふ] のリスト。大事な数字・語は《》で囲む）。
    core: 2回目以降に読む短いまとめ。clue: (名前, 文) の手がかり。"""
    STAGES[sid] = dict(name=name, enemy=enemy, lesson=lesson, core=core or lesson[-3:], clue=dict(name=clue[0], text=clue[1]) if clue else None, boss=boss, skill=skill)

def ENEMY(eid, name, weak, look, boss=False, tags=None, art=None):
    """eid: ローマ字の短いid。name: カタカナの魔物名（名前で中身がわかる）。weak: 弱点の分野（短く）。
    look: 見た目の説明。tags: 体に書く大きなキーワード・数字（1〜3個、各6文字以内）。
    art: 絵の指定 dict(b=形, c='#色', m=表情, p=[小物])。
      形 b：truck（トラック）doc（書類）clock（時計）sign（丸い標識）cone（三角コーン）tire（タイヤ）bottle（びん）box（荷物の箱）
            ghost（おばけ）blob（まるい生き物）stamp（はんこ）phone（電話・タブレット）car（乗用車）
      表情 m：smile / smug（にやり）/ o（おどろき）。小物 p：crown（王冠・ボス）zzz（眠い）sweat（あせ）x（大きな×）smoke（けむり）horn（つの）"""
    ENEMIES[eid] = dict(name=name, weak=weak, look=look, boss=boss, tags=tags or [], area=_cur['town'], art=art or dict(b='blob'))

def _q(id, kid, topic, stage, kind, question, choices, answer, expl, cexp, hint='', src='JIGYO', ref='', enemy=None, pool='practice', town=None, subject=None):
    town = town or _cur['town']
    assert 0 <= answer < len(choices) and len(cexp) == len(choices), id
    assert id not in {x['id'] for x in Q}, id
    t, u = SRC[src]
    Q.append(dict(id=id, pool=pool, kind=kind, enemy=enemy, mock_set=None, subject=subject or SUBJ[town[0]], topic=topic,
        knowledge_id=kid, town=town, stage=stage, difficulty=1, question=question, choices=choices, answer=answer, shuffle='all',
        hint=hint, weakness_tag=None, explanation=expl, choice_explanations=cexp, source_title=t, source_url=u, legal_reference=ref or t,
        checked_date='2026-12-04', effective_from=None, drafted_by='Claude', checked_by=None, approved_by=None, review_status='draft', data_version=DV))

def m5(id, kid, topic, stage, question, choices, ans, expl, cexp, hint='', src='JIGYO', ref=''):
    """4択の本番形式の問題（choices は4つ）。stage: 1〜4（ボスで出す問題は 4 まででよい）。"""
    _q(id, kid, topic, stage, 'mcq5', question, choices, ans, expl, cexp, hint, src, ref)

def sit(id, kid, topic, stage, enemy, text, ch, ans, expl, ce, src='JIGYO', ref=''):
    """戦闘の場面問題（3択）。enemy はその場面の魔物のid。"""
    _q(id, kid, topic, stage, 'situation', text, ch, ans, expl, ce, '', src, ref, enemy=enemy)

def ident(enemy, stage, kid, text, ch, ans, expl, ce, src='JIGYO', ref=''):
    """魔物の正体を見抜く問題（3択）。"""
    _q('ID-' + enemy, kid, 'identify', stage, 'situation', text, ch, ans, expl, ce, '', src, ref, enemy=enemy)

def mock(id, kid, question, choices, ans, expl, cexp, src='JIGYO', ref='', town=None):
    """模試専用の4択（冒険では出ない）。"""
    _q(id, kid, 'mock', 0, 'mcq5', question, choices, ans, expl, cexp, '', src, ref, pool='mock', town=town)

def AIKO(topic, word, ans):
    """合言葉（ひっかけの読み方）：topic はその町の問題の topic、word は問題に出る言葉、ans は見分け方（1〜2文）。町あたり4〜5個。"""
    AIKO_L.append(dict(id='AK%s%02d' % (_cur['town'], len([a for a in AIKO_L if a['town'] == _cur['town']]) + 1), town=_cur['town'], topic=topic, word=word, ans=ans))

def load():
    for p in sorted(glob.glob(os.path.join(H, 'ut_*.py'))):
        exec(open(p).read(), globals())
    TOPIC = {}
    for x in Q:
        if x['pool'] == 'practice' and x['topic'] != 'identify': TOPIC.setdefault(x['knowledge_id'], x['topic'])
    for x in Q:
        if x['pool'] == 'mock': x['topic'] = TOPIC.get(x['knowledge_id'], x['subject'])
    return TOWNS, STAGES, ENEMIES, Q

if __name__ == '__main__':
    load()
    from collections import Counter
    print(len(TOWNS), 'towns', len(STAGES), 'stages', len(ENEMIES), 'enemies', len(Q), 'questions', Counter((x['town'], x['pool']) for x in Q))
