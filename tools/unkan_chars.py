# 仲間（data/characters.json）、合言葉（data/aikotoba.json）、出題範囲表（data/syllabus.json）を作る
import json, os
import unkan_content as C
H = os.path.dirname(os.path.abspath(__file__)); D = os.path.join(H, '..', 'data')
TOWNS, STAGES, ENEMIES, Q = C.load()
CH = dict(
    members=dict(
        tenko=dict(name='テンコ', role='事業法と労働時間の案内役（点呼と事務の補助者）', subject='貨物自動車運送事業法', kuchiguse='記録は、決まった期間、きちんと残しましょう。',
                   tips=['「認可」は前もって許しをもらう、「届出」は知らせる。どちらか、よく読みましょう。', '保存期間は「1年」と「3年」を区別して覚えましょう。', '点呼は「乗務前」「乗務後」、とどかないときは「中間点呼」も。']),
        seibi=dict(name='セイビ', role='道路運送車両法の案内役（整備管理者）', subject='道路運送車両法', kuchiguse='運行の前に、日常点検っす。',
                   tips=['変更登録・移転登録は「15日以内」の申請っす。期限の数字に注意っす。', '大きさは「長さ12m・幅2.5m・高さ3.8m」っす。', '日常点検と定期点検、だれがいつやるかを区別するっす。']),
        handle=dict(name='ハンドル', role='道路交通法と実務の案内役（ベテラン運転者）', subject='道路交通法', kuchiguse='道の上じゃ、知らなかったは通用しねえ。',
                    tips=['距離の数字は「5m」「10m」などがある。どこが何mか、セットで覚えな。', '合図は「30m手前」、進路変更は「3秒前」だ。', '停止距離は「空走距離＋制動距離」。国の資料の例（10t車）では、制動距離は40km/hで13.3m、80km/hで50.3mだ。']),
        wakaba=dict(name='ワカバ', role='実務の質問役（新人ドライバー）', subject='実務上の知識及び能力', kuchiguse='わからないことは、すぐ聞きます！',
                    tips=['計算問題は、休憩の時間を足しわすれないようにします！', '問題文の時刻と距離を、一つずつ書き出します！']),
        roshi=dict(name='ゲン', role='先生（元・統括運行管理者）', subject='', kuchiguse='安全は、つなぐものだ。',
                   tips=['問題は最後まで読め。「誤っているもの」を選ぶ問題に気をつけろ。', '「すべて」「必ず」は、例外が1つでもあれば誤りだ。', '合格は合計18問（6割）以上、かつ各分野1問以上（実務は2問以上）だ。']),
    ),
    subjectMember={'貨物自動車運送事業法': 'tenko', '道路運送車両法': 'seibi', '道路交通法': 'handle', '労働基準法': 'tenko', '実務上の知識及び能力': 'handle'},
    boss={},
)
json.dump(CH, open(os.path.join(D, 'characters.json'), 'w'), ensure_ascii=False, indent=1)

AK = dict(tips=[
    dict(id='AK001', town='V0', topic='*', word='「すべて」「必ず」「いかなる場合も」「決して」', ans='言い切る言葉がある選択肢は、例外が1つでもあれば誤りになる。'),
    dict(id='AK002', town='V0', topic='*', word='「誤っているものはどれか」', ans='問題の最後を必ず読む。正しいものを探すのか、誤っているものを探すのかで、答えが逆になる。'),
    dict(id='AK003', town='V0', topic='*', word='「2つ選べ」「組み合わせ」', ans='運行管理者試験には、正しいものを2つ選ぶ問題や、組み合わせの問題もある。1つずつ正誤を決めてから答える。'),
] + C.AIKO_L)
json.dump(AK, open(os.path.join(D, 'aikotoba.json'), 'w'), ensure_ascii=False, indent=1)

SY = dict(items=[])
n = {}
for t in C.ORDER:
    if t not in TOWNS: continue
    topics = {}
    for q in Q:
        if q['town'] == t and q['pool'] in ('practice', 'mock') and q['topic'] not in ('identify', '試験のしくみ'):
            topics.setdefault(q['topic'], set()).add(q['knowledge_id'])
    for tp, kids in topics.items():
        k = t[0]; n[k] = n.get(k, 0) + 1
        SY['items'].append(dict(id=f'{k}-{n[k]:02d}', subject=C.SUBJ[k], area=TOWNS[t]['name'], item=tp, kid_prefixes=sorted(kids)))
json.dump(SY, open(os.path.join(D, 'syllabus.json'), 'w'), ensure_ascii=False, indent=1)
print('chars ok', len(AK['tips']), 'tips', len(SY['items']), 'syllabus items')
