# 運行管理者RPG の物語の骨組み（先生・仲間・ボスのあと・技・試験の説明）
G = 'ゲン'
MATE = {  # 町ごとにいっしょに歩く仲間
    'J1': 'tenko', 'J2': 'tenko', 'J3': 'tenko', 'J4': 'tenko', 'J5': 'tenko',
    'S1': 'seibi', 'S2': 'seibi', 'D1': 'handle', 'D2': 'handle', 'D3': 'handle',
    'R1': 'tenko', 'R2': 'tenko', 'R3': 'tenko', 'P1': 'handle', 'P2': 'wakaba',
}
NAME = dict(hero='主人公', tenko='テンコ', seibi='セイビ', handle='ハンドル', wakaba='ワカバ')
JOIN = {
    'J1': [['？？？', 'あ、新しい運行管理者さんですね！ わたしはテンコ。点呼と事務の補助をしています。'],
           ['テンコ', 'おじいさまが倒れてから、この会社はめちゃくちゃで……。事故も違反も続いて、来月には国の監査があるんです。'],
           ['テンコ', 'ゲンさんの教えを、いっしょに思い出しましょう。まずは《事業のルール》からですよ。'], 'テンコが仲間に加わった！'],
    'S1': [['？？？', 'おっ、社長っすか！ 自分、セイビっす。新潟営業所で整備管理者をやってるっす。'],
           ['セイビ', 'ゴリオシ物流の仕事を受けてから、点検するひまもないっす。ブレーキもタイヤも、もう限界っす。'],
           ['テンコ', '{n}さん、わたしは本社の事務にもどりますね。車のことは、セイビさんがいちばんくわしいですよ。'],
           'テンコがパーティーをはなれた。', ['セイビ', 'ここからは《道路運送車両法》。車の登録・検査・点検・保安基準っす。'], 'セイビが仲間に加わった！'],
    'D1': [['？？？', 'よう、若社長。おれはハンドル。この道35年の運転者だ。'],
           ['ハンドル', 'じいさんには世話になった。そのじいさんの会社が、事故だらけってのは見てられねえ。'],
           ['セイビ', '自分は車庫にもどって整備を続けるっす。道のルールは、ハンドルさんにまかせるっす！'],
           'セイビがパーティーをはなれた。', ['ハンドル', 'ここからは《道路交通法》だ。道の上のルールを、体で覚えようぜ。'], 'ハンドルが仲間に加わった！'],
    'R1': [['テンコ', '{n}さん！ 本社から応援に来ました。'],
           ['テンコ', 'ゴリオシ物流の無理な仕事で、運転者さんたちの働く時間がめちゃくちゃなんです。労働時間のルールを、いっしょに確かめましょう。'],
           ['ハンドル', 'そうか、時間のことならテンコのほうが細かいな。おれは道路で待ってるぜ。'],
           'ハンドルがパーティーをはなれた。', 'テンコが仲間に加わった！'],
    'P1': [['ハンドル', 'よう、若社長。最後は実務だ。運転の現場のことなら、おれにまかせろ。'],
           ['テンコ', 'ハンドルさん、よろしくお願いしますね。わたしは本社で、監査の書類をそろえておきます。'],
           'テンコがパーティーをはなれた。', 'ハンドルが仲間に加わった！'],
    'P2': [['ワカバ', '{n}さん！ 新人ドライバーのワカバです！ 全国の営業所で、{n}さんのうわさを聞きました！'],
           ['ワカバ', 'わたしも安全な運転者になりたいです。最後の監査、いっしょに行かせてください！'],
           ['ハンドル', 'ワカバか。いい目をしてるな。若社長、こいつに運行管理の背中を見せてやれ。'],
           'ハンドルがパーティーをはなれた。', 'ワカバが仲間に加わった！'],
}
# 技：町ごとに主人公の技1つ＋仲間の技1つ（kids はその町のステージ1・3の知識から自動で選ぶ）
SK = {
    'J1': ('kyoka', '安全ゴーグル', 'identify', 'ninka', '認可と届出', 'hit'),
    'J2': ('sennin', '選任届', 'hit', 'hojo', '補助者', 'guard'),
    'J3': ('tenko', '対面点呼', 'hit', 'kenchi', 'アルコール検知', 'identify'),
    'J4': ('kiroku', '業務の記録', 'hit', 'sokuhou', '24時間速報', 'guard'),
    'J5': ('shidou', '指導監督', 'hit', 'shindan', '適性診断', 'heal'),
    'S1': ('shaken', '車検証', 'hit', 'hyoushou', '検査標章', 'identify'),
    'S2': ('tenken', '日常点検', 'hit', 'seibi', '整備管理', 'heal'),
    'D1': ('aizu', '合図', 'hit', 'kakunin', '安全確認', 'guard'),
    'D2': ('oikoshi', '追越し禁止', 'hit', 'sekisai', '積載制限', 'identify'),
    'D3': ('kyugo', '救護', 'heal', 'shiyousha', '使用者の義務', 'hit'),
    'R1': ('36kyoutei', '36協定', 'hit', 'nenkyu', '年休', 'heal'),
    'R2': ('kousoku', '拘束時間', 'hit', 'kyuusoku', '休息期間', 'heal'),
    'R3': ('chudan', '運転の中断', 'heal', 'bunkatsu', '分割休息', 'guard'),
    'P1': ('teishi', '停止距離', 'hit', 'shikaku', '死角の確認', 'identify'),
    'P2': ('keikaku', '運行計画', 'hit', 'anzen', '安全をつなぐ', 'heal'),
}


def world(TOWNS, ORDER, ENEMIES, Q=None):
    import unkan_content as C
    Q = C.Q
    kids = lambda t, st: list(dict.fromkeys(q['knowledge_id'] for q in Q if q['town'] == t and q['stage'] == st and q['pool'] == 'practice' and q['topic'] != 'identify'))
    skills = {}
    for t in ORDER:
        a, an, at, b, bn, bt = SK[t]; mate = MATE[t]
        for sid, nm, typ, user, st in [(a, an, at, 'hero', 1), (b, bn, bt, mate, 3)]:
            k = kids(t, st)[:2] or kids(t, 1)[:2]
            pre = t[0]
            eff = dict(identify=dict(type='identify'), guard=dict(type='guard'),
                       heal=dict(type='heal', rate=.15, mult=2 if user != 'hero' else 1.5, text=f'「{nm}」で体勢を立て直し、弱点を突いた！'),
                       hit=dict(type='hit', on=pre, mult=2.5, base=1.5, text=f'「{nm}」で弱点を突いた！'))[typ]
            desc = dict(identify='敵の正体と弱点を見抜く。見抜いた敵は再生しなくなり、受けるダメージが1.5倍になる。',
                        guard='予告中に使うと、たいさくを誤っても大技のダメージが半分になる。',
                        heal='味方全員のHPを15%回復し、敵に強い攻撃をする。',
                        hit=f'弱点を突く強い攻撃（{C.SUBJ[pre]}の魔物には2.5倍、それ以外は1.5倍）。')[typ]
            skills[sid] = dict(name=nm, user=user, mp=2 if typ in ('identify', 'guard') else 3, kids=k, desc=desc, effect=eff)
    joins = {}
    for t, lines in JOIN.items():
        if t in TOWNS:
            j = dict(member=MATE[t], party=['hero', MATE[t]], lines=lines)
            if t in ('R1', 'P1'): j.update(key=MATE[t] + t, catchUp=2)
            elif t in ('S1', 'D1', 'P2'): j.update(catchUp=2)  # 新しい仲間も、主人公より2つ下のレベルまで追いつく
            joins['hq' if t == 'J1' else 't' + t] = j
    bossAfter = {}
    for i, t in enumerate(ORDER):
        L = list(TOWNS[t]['boss_after'])
        bossAfter[t + '-boss'] = dict(flags=[t.lower() + 'clear'], lines=L)
        if i == len(ORDER) - 1:
            bossAfter[t + '-boss'].update(cleared=True, clearReport=True, back=dict(map='hq', x=8, y=8), roll=[
                '――おめでとう！ 「ツナグ運送」の物語は、これで完結です。――',
                '主人公：{n}（Lv{lv}）\n仲間：テンコ（点呼の補助者）・セイビ（整備管理者）・ハンドル（ベテラン運転者）・ワカバ（新人ドライバー）\n先生：ゲン（元・統括運行管理者）',
                '学んだ知識 {learned}こ／習得 {mastered}こ\n判断・解答 {answers}回（正しい {rate}%）\n学習時間 {time}',
                'この旅で身につけた知恵が、本物の試験と、運転者の安全を守る力になりますように。',
                '――おわり――',
            ], after=['（エンディングのあとも、続けられます。いまの記録を残しました）', ['ゲン', '{n}、おかえり。仕上げは《試験センター》の模試だ。本番と同じ30問・90分で、合格ラインを確かめてこい。']])
    base = dict(
        hero=dict(id='hero', name='ユウ', lv=1, hp=30, mhp=30, mp=8, mmp=8, atk=9, **{'def': 4}),
        tenko=dict(id='tenko', name='テンコ', lv=1, hp=26, mhp=26, mp=10, mmp=10, atk=7, bonusPrefix='JR', **{'def': 5}),
        seibi=dict(id='seibi', name='セイビ', lv=10, hp=64, mhp=64, mp=26, mmp=26, atk=16, bonusPrefix='S', **{'def': 12}),
        handle=dict(id='handle', name='ハンドル', lv=14, hp=80, mhp=80, mp=30, mmp=30, atk=19, bonusPrefix='DP', **{'def': 14}),
        wakaba=dict(id='wakaba', name='ワカバ', lv=24, hp=110, mhp=110, mp=44, mmp=44, atk=24, bonusPrefix='P', **{'def': 18}),
    )
    tut = ['nemuke']
    story = dict(
        opening=[
            '――春。東京の下町にある、小さな運送会社「ツナグ運送」。',
            '創業者の祖父が倒れ、{n}が会社を継ぐことになった。持っているのは、運行管理者の資格をめざす気持ちだけ。',
            ['ゲン', '（電話の声）{n}か。おれはゲン。じいさんの右腕で、統括運行管理者をやっていた。いまは引退した身だがな。'],
            ['ゲン', '会社は事故と違反だらけだ。来月には国の監査がある。このままじゃ《事業停止》もありうる。'],
            ['ゲン', 'まずは本社の《点呼場》に来い。左上の建物だ。'],
        ],
        mentor=dict(
            name=G, tutorialEnemy=tut[0] if tut else None,
            notYet='（先に点呼場のゲンさんに会おう。点呼場は、本社の左上の建物だ）',
            intro=[
                [G, '来たか、{n}。運行管理者は、運転者が安全に走れるよう、点呼・乗務の管理・指導をする仕事だ。'],
                [G, '試験の分野は5つ。《貨物自動車運送事業法》、《道路運送車両法》、《道路交通法》、《労働基準法》、《実務上の知識及び能力》だ。'],
                [G, '試験は《30問》を《90分》で解く。'],
                [G, '合格は、30問中《18問》（60%）以上の正解だ。'],
                [G, 'そのうえ、法令の4分野は《各1問以上》、実務上の知識及び能力は《2問以上》の正解が要る。'],
                [G, 'ところで、これを持っていけ。じいさんの《安全ゴーグル》だ。かけると、事故や違反の原因が魔物の姿で見える。'],
                [G, 'ほら、点呼場にもう1匹いるぞ。正しい知識で答えれば、魔物は消える。やってみろ！'],
            ],
            lose=[[G, '最初はそんなもんだ。休んで、もう一度来い。']],
            after=[
                [G, 'いいぞ。それが、このゴーグルの使い方だ。'],
                [G, '「やくそう」を3つ持っていけ。まずは、この東京本社営業所を立て直すぞ。構内の現場を順に回るんだ。'],
                [G, '記録（セーブ）は、各営業所の《事務所》で「記録」をすると残る。国の監査の前には、必ず記録しておけ。（記録をつけたほうがよい時は、窓口の上に💬が出る）'],
                [G, '問題を解いた「学びの記録」は自動で残る。覚えたことは消えないから安心しろ。'],
                '{n}はやくそうを3つ受け取った。',
            ],
            idle=['あせるな。ひとつずつだ。事業・車・道・時間・実務。順番に身につけろ。', '知識は使わないとさびる。さびたら、思い出せばいい。'],
            clearedMenu=None,
        ),
        joins=joins, bossAfter=bossAfter, wildDefault=tut,
        examNote='本番・弱点・再挑戦',
        examRule='本番は、貨物自動車運送事業法8問・道路運送車両法4問・道路交通法5問・労働基準法6問・実務上の知識及び能力7問の30問を90分で解きます。合計で18問（60%）以上、かつ各分野1問以上（実務上の知識及び能力は2問以上）の正解で合格です。',
        subjects=[C.SUBJ[k] for k in 'JSDRP'],
        roadmap=[['導入', 2], ['事業法', 20], ['車両法', 10], ['道交法', 12], ['労基法', 16], ['実務', 14], ['模擬試験', 10]],
    )
    return dict(base=base, memberNames=NAME, subjectByPrefix={k: v for k, v in C.SUBJ.items()}, chapterOf=dict(J=1, S=2, D=3, R=4, P=5),
                skills=skills, story=story,
                items={'yakusou': dict(name='やくそう', price=8, desc='味方1人のHPを最大HPの3割（15以上）回復'),
                       'mizu': dict(name='まほうのみず', price=15, desc='味方1人のMPを5回復'),
                       'jouyaku': dict(name='上やくそう', price=60, desc='味方1人のHPを最大HPの7割（40以上）回復（知恵の釜でも作れる）'),
                       'keshi': dict(name='けしけし草', price=0, desc='問題に答える時に使うと、まちがいの選択肢を1つ消す。ヒントを使ったあつかいになる（知恵の釜で作る）')},
                recipes={'keshi': dict(need=[['yakusou', 2]]), 'jouyaku': dict(need=[['yakusou', 2], ['mizu', 1]])})
