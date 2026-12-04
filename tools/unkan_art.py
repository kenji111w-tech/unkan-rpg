# 魔物の絵の指定（町ファイルの art を上書きする）。名前と見た目で中身が思い出せるように、小物と文字を足す
# b 形 / c 色 / m 表情 / p 小物 / s 看板・書類の文字 / bt 禁止マークの文字 / ct カレンダーの数字
A = {
    # J1 事業の許可・事業計画・運賃
    'mukyoka': dict(b='box', c='#b07a3c', m='smug', p=['ban'], bt='許'),
    'kekkaku': dict(b='ghost', c='#8a7fb8', m='smug', p=['papers', 'calendar'], ct='5年'),
    'muninka': dict(b='truck', c='#c0392b', m='smug', p=['ban', 'arrow'], bt='認'),
    'unchindamari': dict(b='doc', c='#d9c46a', m='o', s='運賃表', p=['calendar', 'sweat'], ct='30'),
    'todokenashi': dict(b='stamp', c='#7b2d26', m='smug', p=['papers', 'horn']),
    # J2 運行管理者の選任
    'kazutarazu': dict(b='ghost', c='#7f8fa6', m='smug', p=['seat']),
    'hojomakase': dict(b='stamp', c='#b85c38', m='smug', p=['zzz', 'papers']),
    'gyomuwasure': dict(b='clock', c='#5b8c5a', m='o', p=['papers', 'sweat']),
    'karouoshi': dict(b='truck', c='#6c5b7b', m='smug', p=['zzz', 'arrow']),
    'musennin': dict(b='doc', c='#34495e', m='smug', s='選任届', p=['seat', 'horn']),
    # J3 点呼
    'fuchokakushi': dict(b='blob', c='#c27c8e', m='smug', p=['mug', 'zzz']),
    'hokokunashi': dict(b='ghost', c='#9aa5b1', m='o', p=['arrow', 'sweat']),
    'chukannuki': dict(b='phone', c='#3d7ea6', m='smug', p=['ring', 'x']),
    'kenchikowashi': dict(b='bottle', c='#6a994e', m='smug', p=['wrench', 'smoke']),
    'tenkonuki': dict(b='ghost', c='#2c2c54', m='smug', p=['ban', 'smoke'], bt='点'),
    # J4 記録・事故報告
    'kirokunashi': dict(b='clock', c='#7a8a99', m='smug', p=['papers', 'x']),
    'motasezu': dict(b='doc', c='#e8e2cc', m='smug', s='運行指示書', p=['arrow']),
    'damarikomi': dict(b='phone', c='#3c3c46', m='smug', p=['ban'], bt='報'),
    'okureru': dict(b='doc', c='#d9c9a3', m='o', s='事故報告書', p=['calendar', 'sweat'], ct='30'),
    'jikokakushi': dict(b='ghost', c='#2f2f3a', m='smug', p=['papers', 'smoke']),
    # J5 指導監督・異常気象
    'oshiezu': dict(b='sign', c='#f2f2f2', m='smug', s='指導なし', p=['zzz']),
    'daredemo': dict(b='stamp', c='#b5543c', m='smug', p=['papers', 'horn']),
    'mishindan': dict(b='doc', c='#cfe3f0', m='o', s='適性診断', p=['sweat']),
    'hashirase': dict(b='blob', c='#e8f2fa', m='smug', p=['snow', 'arrow']),
    'shidounashi': dict(b='ghost', c='#bcd8ee', m='smug', p=['snow', 'papers']),
    # S1 登録・検査
    'mutouroku': dict(b='truck', c='#8a8f99', m='smug', p=['noplate']),
    'furumeigi': dict(b='ghost', c='#c9d3e0', m='smug', p=['papers', 'calendar'], ct='15'),
    'shakengire': dict(b='truck', c='#b5652b', m='smug', p=['rust', 'calendar'], ct='×'),
    'harippa': dict(b='sign', c='#e0a030', m='smug', s='標章', p=['papers', 'sweat']),
    'mushaken': dict(b='truck', c='#3a3f4a', m='smug', p=['noplate', 'smoke', 'horn']),
    # S2 点検・整備・保安基準
    'mitenken': dict(b='tire', c='#4a4a4a', m='smug', p=['flat', 'sweat']),
    'misennin': dict(b='ghost', c='#a8c4e0', m='smug', p=['seat', 'wrench']),
    'dekasugi': dict(b='truck', c='#7a5c9e', m='o', p=['cargo', 'scale']),
    'souchihazushi': dict(b='cone', c='#e86a2a', m='smug', p=['wrench']),
    'fuseibi': dict(b='truck', c='#2e2e36', m='smug', p=['rust', 'smoke', 'horn']),
    # D1 車両の種類・速度・合図
    'kubunmachi': dict(b='truck', c='#c0703a', m='smug', p=['sweat']),
    'gochamaze': dict(b='box', c='#8a6d3b', m='o', p=['cargo', 'sweat']),
    'hayasugi': dict(b='sign', c='#d23b3b', m='smug', s='120', p=['arrow']),
    'winkerwasure': dict(b='car', c='#3a7bd5', m='smug', p=['x', 'arrow']),
    'isoge': dict(b='clock', c='#5a3d8a', m='smug', p=['arrow', 'horn', 'smoke']),
    # D2 追越し・駐停車・積載
    'oikoshi': dict(b='truck', c='#d26a2a', m='smug', p=['arrow', 'smoke']),
    'kadotome': dict(b='cone', c='#e08a1e', m='smug', p=['ban'], bt='P'),
    'fusagi': dict(b='blob', c='#c23b3b', m='smug', p=['ban', 'sweat'], bt='P'),
    'tsumisugi': dict(b='box', c='#8a6d3b', m='o', p=['cargo', 'scale', 'sweat']),
    'tsumekome': dict(b='box', c='#6b4a2a', m='smug', p=['cargo', 'scale', 'horn']),
    # D3 酒気帯び・事故・使用者
    'horoyoi': dict(b='bottle', c='#b8455a', m='smug', p=['mug', 'zzz']),
    'nigedashi': dict(b='ghost', c='#8aa0c8', m='o', p=['arrow', 'sweat']),
    'nikuzure': dict(b='box', c='#9a7a4a', m='smug', p=['rope', 'cargo']),
    'yonin': dict(b='stamp', c='#c23b3b', m='smug', p=['papers', 'x']),
    'minogashi': dict(b='bottle', c='#5a2d4a', m='smug', p=['blind', 'horn']),
    # R1 労働基準法
    'mukyotei': dict(b='clock', c='#c0392b', m='smug', p=['papers', 'horn']),
    'warikechi': dict(b='blob', c='#d4a017', m='smug', p=['purse', 'sweat']),
    'yukyukeshi': dict(b='doc', c='#7f8c8d', m='smug', s='有給休暇', p=['eraser']),
    'totsukubi': dict(b='stamp', c='#8e44ad', m='smug', p=['calendar', 'horn'], ct='30'),
    'tadabata': dict(b='clock', c='#6c3483', m='smug', p=['papers', 'purse', 'horn']),
    # R2 拘束時間・休息期間
    'nagashibari': dict(b='clock', c='#a04000', m='smug', p=['rope', 'sweat']),
    'furusuji': dict(b='ghost', c='#95a5a6', m='smug', p=['papers', 'x']),
    'yasumasezu': dict(b='clock', c='#5d6d7e', m='o', p=['ring', 'zzz']),
    'mainichilong': dict(b='truck', c='#1f618d', m='smug', p=['arrow', 'night']),
    'hikinobashi': dict(b='clock', c='#922b21', m='smug', p=['rope', 'horn']),
    # R3 運転時間・特例
    'nonstop': dict(b='truck', c='#cb4335', m='o', p=['arrow', 'smoke']),
    'untenzuke': dict(b='blob', c='#b03a2e', m='smug', p=['sweat', 'zzz']),
    'komagire': dict(b='ghost', c='#6c3483', m='o', p=['scissors', 'zzz']),
    'kyujitsubushi': dict(b='doc', c='#212f3d', m='smug', s='休日', p=['calendar', 'x'], ct='×'),
    'muridaiya': dict(b='doc', c='#7b241c', m='smug', s='運行計画', p=['papers', 'horn']),
    # P1 運転の特性・健康
    'p1kuusou': dict(b='truck', c='#c0392b', m='o', p=['arrow', 'sweat']),
    'p1makikomi': dict(b='tire', c='#34495e', m='smug', p=['bike', 'horn']),
    'p1jouhatsu': dict(b='ghost', c='#8e9eab', m='o', p=['night']),
    'p1mukokyu': dict(b='blob', c='#6c5ce7', m='o', p=['zzz', 'sweat']),
    'p1tomarenai': dict(b='truck', c='#7b241c', m='smug', p=['cargo', 'smoke', 'zzz']),
    # P2 総まとめ
    'p2muchadia': dict(b='clock', c='#d35400', m='smug', p=['arrow', 'sweat']),
    'p2nimachi': dict(b='box', c='#a0522d', m='smug', p=['zzz', 'calendar'], ct='待'),
    'p2ikinari': dict(b='doc', c='#2980b9', m='o', s='研修なし', p=['x']),
    'p2hankodake': dict(b='stamp', c='#c0392b', m='smug', p=['blind', 'papers']),
    'p2goriosi': dict(b='truck', c='#4a235a', m='smug', p=['cargo', 'horn', 'smoke']),
    # 導入
    'nemuke': dict(b='ghost', c='#c8d0e8', m='o', p=['zzz']),
}
