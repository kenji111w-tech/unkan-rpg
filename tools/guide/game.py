# 攻略サイトの、このゲームだけの設定（tools/guide/build.py が読む）
GAME = '運行管理者RPG'
GOAL = 'ゲームの目的：小さな運送会社「ツナグ運送」を継いだ主人公が、全国の営業所を回って事故や違反の問題を解決しながら、運行管理者（貨物）の知識を学ぶ。'
FLOW = '進め方：営業所の現場に入る → 授業を聞く → 魔物と戦う（問題に答える）→ 手がかりを集める → ボスを倒す → 高速道路で次の営業所へ。'
IDENTIFY = '安全ゴーグル'   # 正体を見抜くとくぎ（ほかに アルコール検知・検査標章・積載制限・死角の確認）
GUARD = '補助者'           # 予告中に身構えるとくぎ（ほかに 24時間速報・安全確認・分割休息）
TUTORIAL = 'はじまり（チュートリアル）'
WHERE_TUTORIAL = 'チュートリアルなど'
ASK = 'こまったら、営業所の人に話しかけると、次に行く所を教えてくれます。'
EXIT_NOTE = '高速道路の行き先（営業所）は、前の営業所のボスを倒すと行けるようになります。'
CHART_SKIP = ('japan',)
INN = '休憩室'
SHOP = '売店'
SPELL = '4択'

REGIONS = [
    ('J', '貨物自動車運送事業法の営業所', '事業計画・運行管理者の選任・点呼・適性診断・運賃と約款など。', ['hq', 'japan', 'tJ2', 'tJ3', 'tJ4', 'tJ5']),
    ('S', '道路運送車両法の営業所', '自動車の登録・検査証と検査標章・点検整備・整備管理者・保安基準。', ['tS1', 'tS2']),
    ('D', '道路交通法の営業所', '速度と合図・積載の制限・酒気帯び・事故の措置・運転免許の種類。', ['tD1', 'tD2', 'tD3']),
    ('R', '労働基準法の営業所', '拘束時間・休息期間・運転時間・連続運転・分割休息など（改善基準告示）。', ['tR1', 'tR2', 'tR3']),
    ('P', '実務の営業所', '停止距離・運行計画と拘束時間の計算・点呼や指導監督の実際・健康管理。', ['tP1', 'tP2']),
]

STUDY_GROUPS = [('貨物自動車運送事業法', ['J1', 'J2', 'J3', 'J4', 'J5']), ('道路運送車両法', ['S1', 'S2']), ('道路交通法', ['D1', 'D2', 'D3']),
                ('労働基準法', ['R1', 'R2', 'R3']), ('実務上の知識及び能力', ['P1', 'P2'])]

# 攻略サイトの図（ステージIDごと）。数字は docs/FACTS.md（改善基準告示、厚労省）で確かめたもの
def _day_fig():
    x0, w = 64, 270
    X = lambda h: x0 + h * w / 24
    rows = [('原則', 13, 11, '拘束13時間', '休息11時間'), ('最大', 15, 9, '拘束15時間', '休息9時間')]
    o = ['<svg viewBox="0 0 340 100" role="img" aria-label="1日の拘束時間と休息期間" style="width:100%;max-width:520px;display:block;margin:8px auto">',
         '<style>.s{font:11px sans-serif;fill:#333}.b{font:bold 12px sans-serif;fill:#222}.w{font:bold 11px sans-serif;fill:#222}</style>',
         f'<text class="s" x="{x0}" y="12">始業から次の始業までの24時間</text>']
    for i, (name, a, b, la, lb) in enumerate(rows):
        y = 22 + i * 38
        o.append(f'<text class="b" x="4" y="{y+17}">{name}</text>')
        o.append(f'<rect x="{x0}" y="{y}" width="{X(a)-x0:.1f}" height="24" rx="4" fill="#f9d9b5" stroke="#8a5a1c"/>')
        o.append(f'<rect x="{X(a):.1f}" y="{y}" width="{X(24)-X(a):.1f}" height="24" rx="4" fill="#bfe3e8" stroke="#2f6f7a"/>')
        o.append(f'<text class="w" x="{(x0+X(a))/2:.1f}" y="{y+16}" text-anchor="middle">{la}</text><text class="w" x="{(X(a)+X(24))/2:.1f}" y="{y+16}" text-anchor="middle">{lb}</text>')
    o.append('</svg>')
    return ''.join(o)

FIGURES = {
    'R2-1': [('図：1日の拘束時間と休息期間', _day_fig(), '拘束は原則13時間、延ばしても15時間まで（14時間超は週2回までが目安）。休息は継続11時間以上に努め、9時間を下回らない。')],
}
FIGURES['P2-2'] = FIGURES['R2-1']
# 絵と要点（data/pics.json。ゲームの「絵で見る」と同じ絵）
import json as _json, pathlib as _pl
_R = _pl.Path(__file__).resolve().parents[2]
_PICS = {f['id']: f for f in _json.loads((_R / 'data' / 'pics.json').read_text())}
for _sid, _st in _json.loads((_R / 'data' / 'world.json').read_text())['stages'].items():
    for _k in _st.get('pics', []):
        _f = _PICS[_k]; FIGURES.setdefault(_sid, []).append((f"絵：{_f['name']}（{_f['short']}）", _f['svg'], f"ひとことで：{_f['analogy']}　覚えるポイント：{_f['point']}"))

# 分野（topic）が oboe.js の __OTHER にあるときに出す予備のこつ（build.py の tip_for が使う）
OTHER_TIP = None  # この本では __OTHER が空なので使わない
