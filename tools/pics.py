# 「絵で見る」の絵（自作の SVG）とたとえ → data/pics.json
# 数字は docs/FACTS.md で確かめたものだけ（改善基準告示：厚労省 トラック運転者の労働時間等のページ・パンフレット）
import json, pathlib

W, H = 240, 150
SKY, LINE = '#eef4fb', '#3a3a48'

def svg(body, alt):
    return f'<svg viewBox="0 0 {W} {H}" class="pic-svg" role="img" aria-label="{alt}"><rect width="{W}" height="{H}" fill="{SKY}"/>' + body + '</svg>'
def label(x, y, t, size=11, col='#222', anchor='middle', bold=True):
    return f'<text x="{x}" y="{y}" font-size="{size}" fill="{col}" text-anchor="{anchor}" font-weight="{"bold" if bold else "normal"}" font-family="sans-serif">{t}</text>'
def seg(x, w, y, h, col, t='', tc='#fff', size=9):
    return f'<rect x="{x:.1f}" y="{y}" width="{w:.1f}" height="{h}" fill="{col}" stroke="#fff" stroke-width="1"/>' + (label(x + w / 2, y + h / 2 + size * 0.38, t, size, tc) if t else '')

PICS = []
def add(id, group, name, short, analogy, point, body, src):
    PICS.append(dict(id=id, group=group, name=name, short=short, analogy=analogy, point=point, svg=svg(body, name), src=src))

# 1 拘束時間と休息期間（1日＝24時間の帯）
x0, w = 10, 220; X = lambda h: x0 + w * h / 24
DRV, WRK, RST, OFF = '#3b6aa8', '#7a9cc8', '#f2a33a', '#9ac48a'
body = label(120, 14, '1日（24時間）の使い方の例', 10.5, '#1d3d6b')
parts = [(0, 3, DRV, '運転'), (3, 4, WRK, '荷役'), (4, 5, RST, '休憩'), (5, 9, DRV, '運転'), (9, 10, WRK, '荷待ち'), (10, 13, DRV, '運転'), (13, 24, OFF, '休息期間')]
for a, b, col, t in parts: body += seg(X(a), X(b) - X(a), 40, 26, col, t if b - a >= 3 else '', '#fff' if col != OFF else '#1f4a14', 9.5)
body += ''.join(f'<rect x="{x}" y="22" width="9" height="9" fill="{c}"/>' + label(x + 12, 30, t, 8.5, '#333', 'start', False) for x, c, t in ((40, DRV, '運転'), (80, WRK, '荷役・荷待ち'), (150, RST, '休憩'), (186, OFF, '休息')))
body += (f'<path d="M{X(0)} 74 v6 h{X(13)-X(0):.1f} v-6" fill="none" stroke="#b0301a" stroke-width="1.6"/>' + label(70, 94, '拘束時間 13時間以内', 10, '#b0301a')
         + f'<path d="M{X(13):.1f} 74 v6 h{X(24)-X(13):.1f} v-6" fill="none" stroke="#2a7a2a" stroke-width="1.6"/>' + label(182, 94, '休息 継続11時間以上', 9, '#2a7a2a')
         + label(120, 126, '休憩・荷待ちも拘束時間にふくむ', 10.5) + label(120, 142, '延長は最大15時間（14時間超は週2回まで）', 9.5, '#333', 'middle', False)
         + label(X(0)+2, 76, '始業', 8, '#555', 'start', False) + label(X(13)+2, 76, '終業', 8, '#555', 'start', False))
add('kosoku', '時間のきまり', '拘束時間と休息期間', '休憩もふくめて数える',
    'お店の「営業時間」のように、仕事の始まり（始業）から終わり（終業）までを全部数えます。休憩や荷待ちの時間も、拘束時間にふくまれます。',
    '1日の拘束時間は13時間以内（延長は最大15時間、14時間超は週2回までが目安）。休息期間は継続11時間以上を与えるよう努め、9時間を下回らない。',
    body, '厚生労働省「トラック運転者の労働時間等の改善基準」（改善基準告示）のページ・パンフレット')

# 2 連続運転時間（4時間で区切る）
x0, w = 10, 220; X = lambda m: x0 + w * m / 270
body = label(120, 16, '連続運転は4時間以内（中断は合計30分以上）', 10.5, '#1d3d6b')
A = [(0, 90, DRV, '運転90分'), (90, 100, RST, ''), (100, 190, DRV, '運転90分'), (190, 200, RST, ''), (200, 260, DRV, '運転60分'), (260, 270, RST, '')]
for a, b, col, t in A: body += seg(X(a), X(b) - X(a), 32, 24, col, t, '#fff', 9)
body += label(120, 70, 'れい1：10分ずつ3回の休憩（合計30分）', 9.5, '#333', 'middle', False)
B = [(0, 240, DRV, '運転4時間'), (240, 270, RST, '30分')]
for a, b, col, t in B: body += seg(X(a), X(b) - X(a), 82, 24, col, t, '#fff' if col == DRV else '#5a3a00', 9)
body += (label(120, 120, 'れい2：4時間運転したら30分休憩', 9.5, '#333', 'middle', False)
         + label(120, 142, '1回の中断は、おおむね連続10分以上', 10.5, '#b0301a'))
add('renzoku', '時間のきまり', '連続運転時間', '4時間ごとに合計30分',
    '長い勉強のとちゅうでこまめに休むように、運転を4時間続けるまでに、合わせて30分以上は中断（原則は休憩）します。10分ずつに分けてもかまいません。',
    '連続運転時間は4時間以内。運転の中断は1回おおむね連続10分以上、合計30分以上。中断は原則として休憩。',
    body, '厚生労働省「トラック運転者の労働時間等の改善基準」（改善基準告示）のページ・パンフレット')


# 3 運転時間（2日平均・2週平均）
body = label(120, 16, '運転時間は「平均」でみる', 11, '#1d3d6b')
for i, (d, h) in enumerate((('1日目', 10), ('2日目', 8))):
    y = 30 + i * 26; body += label(30, y + 15, d, 9.5, '#333') + seg(54, h * 15, y, 20, DRV, f'{h}時間', '#fff', 9.5)
body += (f'<line x1="{54+9*15}" y1="26" x2="{54+9*15}" y2="80" stroke="#b0301a" stroke-width="1.6" stroke-dasharray="4 3"/>' + label(54 + 9 * 15 + 4, 76, '9時間', 9, '#b0301a', 'start')
         + label(120, 98, '(10＋8)÷2＝9時間 → OK（2日平均で9時間以内）', 9.5, '#333', 'middle', False)
         + label(120, 122, '1週は2週平均で44時間以内', 11, '#1d3d6b') + label(120, 140, '2週で88時間まで', 10.5, '#b0301a'))
add('unten', '時間のきまり', '運転時間', '2日平均9時間・2週平均44時間',
    'テストの平均点のように、1日だけ多くても、となりの日と平均して9時間以内ならよい、という考え方です。',
    '運転時間は2日平均で1日9時間以内、2週平均で1週44時間以内（2週で88時間まで）。',
    body, '厚生労働省「トラック運転者の労働時間等の改善基準」（改善基準告示）のページ・パンフレット')


# 4 分割休息
X = lambda h: 30 + 200 * h / 24
body = label(120, 14, '休息を分けるときの合計（例）', 10.5, '#1d3d6b')
body += label(16, 46, '2分割', 9.5, '#333') + seg(X(0), X(4) - X(0), 32, 22, OFF, '4時間', '#1f4a14', 9) + seg(X(4), X(10) - X(4), 32, 22, '#e6e6ea', '仕事', '#555', 9) + seg(X(10), X(16) - X(10), 32, 22, OFF, '6時間', '#1f4a14', 9)
body += label(200, 68, '合計10時間以上', 9.5, '#b0301a')
body += label(16, 96, '3分割', 9.5, '#333') + seg(X(0), X(4) - X(0), 82, 22, OFF, '4時間', '#1f4a14', 9) + seg(X(4), X(8) - X(4), 82, 22, '#e6e6ea', '', '#555') + seg(X(8), X(12) - X(8), 82, 22, OFF, '4時間', '#1f4a14', 9) + seg(X(12), X(16) - X(12), 82, 22, '#e6e6ea', '', '#555') + seg(X(16), X(20) - X(16), 82, 22, OFF, '4時間', '#1f4a14', 9)
body += label(200, 118, '合計12時間以上', 9.5, '#b0301a') + label(120, 142, '1回は継続3時間以上（勤務回数の2分の1まで）', 9.5, '#1d3d6b')
add('bunkatsu', '時間のきまり', '分割休息', '分けるなら合計を多く',
    '1回で長く休めないときは、休みを分けてもよいかわりに、合計を多くします。こま切れの睡眠だけでは疲れがとれにくいのと同じです。',
    '継続9時間以上が困難なとき、1か月程度を限度に全勤務回数の2分の1まで。1回継続3時間以上、2分割は合計10時間以上、3分割は合計12時間以上。',
    body, '厚生労働省「トラック運転者の労働時間等の改善基準」（改善基準告示）のページ・パンフレット')


# 5 2人乗務
X = lambda h: 30 + 200 * h / 28
body = label(120, 14, '2人乗務（体を伸ばして休める設備あり）', 10, '#1d3d6b')
for i, (h, t, sub) in enumerate(((13, '1人：原則13時間', ''), (20, '2人乗務：20時間まで', ''), (24, 'ベッドあり＋運行後11時間休息：24時間', ''), (28, 'さらに8時間以上の仮眠：28時間', ''))):
    y = 26 + i * 26; body += seg(X(0), X(h) - X(0), y, 16, DRV if i else '#7a9cc8', '', '#fff') + label(X(0) + 4, y + 12, t, 8.5, '#fff', 'start')
body += label(120, 140, '休息期間は4時間まで短くできる（2人乗務）', 9.5, '#b0301a')
add('futari', '時間のきまり', '2人乗務', '交代できるから長くできる',
    'リレーで走者を交代できるように、2人で交代して運転できるので、1日の拘束時間を長くできます。そのぶん、休める設備や、運行後の休息が条件になります。',
    '身体を伸ばして休息できる設備があれば拘束20時間まで延長、休息期間は4時間まで短縮。車両内ベッド（長さ198cm以上・幅80cm以上など）で運行終了後に継続11時間以上の休息なら24時間、さらに8時間以上の仮眠で28時間まで。',
    body, '厚生労働省「トラック運転者の労働時間等の改善基準」（改善基準告示）のページ・パンフレット')

out = pathlib.Path(__file__).resolve().parent.parent / 'data' / 'pics.json'
out.write_text(json.dumps(PICS, ensure_ascii=False, indent=1) + '\n')
print('wrote', len(PICS), 'pics ->', out)
