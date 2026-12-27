# 運行管理者RPG ～ツナグ運送～

運行管理者試験（貨物）の合格を目指す、コマンドで戦うブラウザRPG。iPhoneのホーム画面に追加して遊ぶ。乙4 RPG・衛生管理者RPGと同じ作り（エンジン）で、物語・地図・遊び方を運送会社向けにしたもの。

公開ページ：https://kenji111w-tech.github.io/unkan-rpg/

## 中身
- 主人公：祖父から小さな運送会社「ツナグ運送」を継いだ新人の運行管理者。先生は元・統括運行管理者のゲン。仲間はテンコ（点呼の補助者）・セイビ（整備管理者）・ハンドル（ベテラン運転者）・ワカバ（新人ドライバー）。悪い荷主「ゴリオシ物流」の無理と戦いながら、全国の営業所を立て直す。
- 地図：日本地図をトラックで走る（北海道へはフェリー）。連続運転が4時間をこえる前に、SAで合計30分以上休む。こえると居眠り。
- 営業所（15）：事業法（東京・宇都宮・仙台・青森・札幌）→ 車両法（新潟・長野）→ 道路交通法（名古屋・大阪・神戸）→ 労働時間（広島・松山・福岡）→ 実務（鹿児島・東京湾岸）。どの問題も、ゲームの中で先に教えてから出す。
- 問題：886問（練習721・模試専用165）。数字は docs/FACTS.md（公式資料で確認した事実）だけを使い、全問を照合済み。
- ミニゲーム（あそびば）：朝の乗務前点呼（てんこ）、運行計画パズル（うんこう）、保存期間しわけ、事故報告しわけ、改善基準の神経衰弱、期限ならべ。
- 試験センター（タイトル画面）：本番と同じ30問・90分（事業法8・車両法4・道交法5・労基法6・実務7）。本番模試5回分。合格は合計18問（60%）以上、かつ法令4分野は各1問以上・実務は2問以上。

## 起動方法
- GitHub Pages：main の直下（/）を公開している。
- 手元で試す：`python3 -m http.server 8767` を実行し、`http://localhost:8767/` を開く。

## データの作り方（tools/）
- 町ごとの中身：tools/ut_*.py（関数は unkan_content.py）。点検：`python3 tools/check_town.py J1`
- 世界・問題：今は unkan_world.py を実行しない（data/ に直接入れた直しが消える）。data/*.json を直接直し、tools/ut_*.py・unkan_chars.py にも同じ直しを入れる。最初に作ったときは `cd tools && python3 unkan_world.py`／人物・合言葉・出題範囲：`python3 unkan_chars.py`
- 日本地図：unkan_japan.py／物語の骨組み：unkan_story.py／魔物の絵：unkan_art.py
- 点検：check_data.py／check_taught.py／check_terms.py／check_length.py
- 動作確認：tools/uslice.py J1 J2 …（町を順にボスまで）／tools/examtest.py '本番模試' 1

## テスト（tools/）
先にサーバーを起動する（例 `python3 -m http.server 8767`）。どの道具も、ポートは環境変数 PORT で変えられる（付けなければこの本の 8767）。だめなときは rc=1 で終わる。
- まとめて：`bash tools/test_asobiba.sh 8767`（あそびばのテスト一式。test_miniopen・test_playopen・test_playdeep・test_minisize・test_storysize・test_bossnote）
- 起動・全体：`python3 tools/smoke.py`（起動）／ `tools/regress.py`（記録・読み込み・戦いなど）／ `tools/regress3.py`（雑魚とボスに勝てるか）
- 操作・音・絵：`tools/test_controls.py`（斜め歩き・話しかけ）／ `tools/test_sound.py`（曲の切りかえ・オフ）／ `tools/test_pics.py`（絵の文字のはみ出し）／ `tools/test_pics_stage.py`（授業の「絵で見る」）
- 負けたあと：`python3 tools/test_lose.py unkan`（HP 1 でボスに負け、宿屋にもどり回復し、また歩けるか）
- 記録の読み込み：`python3 tools/test_resume.py unkan`（届出→読み直し→つづきから で、済んだステージ・場所・レベル・お金が同じか）
- バックアップ：`python3 tools/test_backup.py unkan`（書き出した文字を、記録の無い状態で貼り付けて読み込み、つづきから で記録が戻るか）
- オフライン：`python3 tools/test_offline.py unkan`（service worker がファイルを持ったあと、ネットを切って読み直し、はじめから で地図に立つ・ミニゲームが開くか）
- オフライン用の一覧：`python3 tools/check_swfiles.py`（ゲームが読むファイルが sw.js の FILES に入っているか。サーバー不要）
- 全部の地図：`python3 tools/test_maps.py unkan`（地図を1つずつ開き、エラー・3Dの画面・村人と出来事の座標を見る）
- 地図の道：`python3 tools/check_reach.py`（入口から壁を通らずに、村人のとなり・出来事まで歩いて行けるか。サーバー不要）
- ステージの順番：`python3 tools/check_order.py`（need の輪・地図に置かれていないステージ・あそびばの unlock。サーバー不要）
- 問題とそれを使う所のつながり：`python3 tools/check_links.py`（練習問題が0問のステージ・敵の area に問題が有るか・あそびばが復習に回す kid が問題の knowledge_id に有るか。模試の回ごとの数も出す。サーバー不要）
- 問題1つ1つの形：`python3 tools/check_qshape.py`（同じ選択肢が2つ・answer が範囲外・問題文や解説が空・選択肢ごとの解説の数・id の重複・同じ町で同じ文と選択肢の重複・出典の欄が空。サーバー不要）
- 出典の欄：`python3 tools/check_sources.py`（出典 URL のドメインが公的か、道具の中の「認めた所」の表に有るか・同じ出典名に別の URL が無いか。FACTS.md にそのまま無い URL の数も出す。サーバー不要）
- 根拠の条と出典欄：`python3 tools/check_refs.py`（根拠の条 legal_reference の法令と、e-Gov の出典欄の法令が同じか。略称の表は FACTS・データにある略称だけ。告示・通達は元の法令にもとづくものとして数えない。`-v` で問題ごとに出す。サーバー不要）
- 外から読みこむもの：`python3 tools/check_external.py`（index.html・js・css・sw.js・manifest の http(s):// を数え、道具の中の表に無いものがあれば失敗。注釈の中の URL は数えない。サーバー不要）
- 解説の中の出典名：`python3 tools/check_expsrc.py`（解説のかっこに書いた機関名と、出典欄の URL の機関が同じか。2つ目の事実を別の資料で確かめたものは tools/expsrc_ok.txt に理由つきで書いて数えない。`-v` で問題ごとに出す。サーバー不要）
- 数字：`python3 tools/check_nums.py`（正しい選択肢と解説に書いた数字＋単位が docs/FACTS.md にあるかを数える。まちがいの選択肢・問題文の数字・条の番号は見ない。計算の答えなど、確かめたものは tools/nums_ok.txt に理由つきで書いて数えない。数えるだけで失敗にはしない。`-v` で問題ごとに出す。サーバー不要）
- 言い切り：`python3 tools/check_strong.py`（解説・ヒントと問題以外の文から「必ず・絶対・すべて・全部・決して・いつも・一番・最も・しかない」などを含む文を集める。こつの文・合言葉のわな・絵の SVG は数えない。資料と同じ強さと確かめた文や物語の文は tools/strong_ok.txt に理由つきで書いて数えない。数えるだけで失敗にはしない。`-v` で文ごとに出す。サーバー不要）
- 期限つきの事実：`python3 tools/check_dates.py`（問題と data/ の文から「〜年〜月まで・以前・限り」を拾い、和暦を西暦に直して今日より前に切れたものを出す。`-s` で「〜から・以降・施行」を拾い、まだ始まっていないもの、始まったのに「予定・これから」と書いたものを出す。数えない文は tools/dates_ok.txt・dates_ok_s.txt。`--today=YYYY-MM-DD` で日付を変えられる。数えるだけで失敗にはしない。サーバー不要）
  - `-a` で正しい選択肢と選択肢ごとの説明を見て、語に「だけ・のみ・限る」も足す（数えない文は tools/strong_ok_a.txt）
  - `-q` で○×問題（答えが「適切」）の問題文、`-j` でミニゲームとまとめ表（数えない文は tools/strong_ok_q.txt・strong_ok_j.txt）
  - `-a` でヒントと選択肢ごとの説明（数えない問題は tools/nums_ok_a.txt）、`-w` で問題以外の文（町の人・合言葉・授業文・絵の説明など。絵の SVG と「1人」「1回」は数えない。数えない文は tools/nums_ok_w.txt）
  - `-j` でミニゲームとまとめ表（js/minidata.js・fire.js・oboe.js の文字列。数えない文は tools/nums_ok_j.txt）
- 模試：`python3 tools/examtest.py "" 1`（模試を最後まで答えて採点）
- 通し：`python3 tools/uslice.py J1 J2 …`（町を順にボスまで。町を省くと全部）／ `python3 tools/monkey.py <種> <秒>`（ランダムに押し続ける）。通しは環境変数 ACC で正解を選ぶ割合を変えられる（例 `ACC=0.5`、付けなければ 1）
- tools/playthrough.py は乙4から写したもので、この本では単独では動かない（test_sound.py が中の関数を使うので残している）
