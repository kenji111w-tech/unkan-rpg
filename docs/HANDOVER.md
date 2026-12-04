# 引き継ぎメモ（運行管理者RPG「ツナグ運送」）

新しいチャットで続けるときは「docs/HANDOVER.md を読んで続けて」と伝えてください。

## 1. 概要
- 運行管理者試験（貨物）を学ぶRPG。衛生管理者RPG（kenji111w-tech/eisei-rpg 0.3.5）のエンジンをコピーして作っている。
- 仕様書：docs/SPEC.md。法令の事実：docs/FACTS.md（調査係が公式資料で確認。「確認済み」だけを問題に使う）。

## 2. ユーザーとの約束（乙4・衛生と同じ）
- 返事は日本語。毎回、最後に時刻を書く。
- 4時間ごとに、正直に進み具合を報告する（send_later で予約）。
- 「作業を止めて下さい」と言われるまで作業を続ける。質問・意見が必要なとき以外は、おすすめで進めてよい。
- 教えてから問う。魔物の名前で中身がわかるようにする。札はキーワード・数字だけ、大きく。
- 公式サイト（e-Gov など）を読む許可はもらっている。
- 個人的な事情は、公開リポジトリに書かない。
- 大きな変更のあとは、別のテスト係エージェントで確認する。

## 3. 作り方
- 町ごとの中身：tools/ut_<町>.py（関数は tools/unkan_content.py）。点検：`python3 tools/check_town.py J1`
- 世界・問題：`cd tools && python3 unkan_world.py`（data/world.json と data/questions.json）
- 仲間・合言葉・出題範囲表：`cd tools && python3 unkan_chars.py`
- 日本地図：tools/unkan_japan.py（`python3 unkan_japan.py` で文字の地図を表示）
- 物語の骨組み（先生ゲン・仲間の加入・技・試験の説明）：tools/unkan_story.py
- テスト：ポート8767でサーバーを立てて tools/smoke.py など

## 4. 今の状態
- 2026-12-04：土台を作成。トラック（世界地図で主人公の代わり）、連続運転時間（1マス15分、4時間までにSAで合計30分以上の中断、こえると居眠り）、営業所で休んだ翌朝の乗務前点呼（js/tenko.js、メニュー「てんこ」でも練習）、フェリー（青森⇔函館）、試験センター（data/config/exam.json：30問90分、合計60%以上＋各分野の最低正解数 minCorrect）、魔物の絵（art.js の LOOK2：ENEMY の art 指定から描く）。
- 町ファイル15本（tools/ut_J1〜P2.py）と導入（ut_V0.py：チュートリアルのネムケ・ゴースト）がそろった。870問（練習720・模試150）、魔物76体。
- ユーザーの希望（12/04）：作成係などのエージェントは多くても1人ずつ。なるべく自分で進める。
- 技：unkan_story.py の SK（町ごとに主人公の技＋仲間の技、ステージ1と3で覚える）。J1の主人公の技「安全ゴーグル」が正体を見抜く技（再生する敵に必要）。
- ボスの正体問題は unkan_world.py が自動で作る。P2のボスのあとがエンディング（storyFinale）。
- 乙4の名残に注意：game.js の R*-boss→fireClear、L1〜P4-boss→乙4エンディング、itemOf の R 判定は、story のときは通らないようにした。
- テスト：tools/uslice.py J1 J2 ...（町を順に、事務所→1〜4→特訓→ボス）。tools/examtest.py '練習模試' 1。
- 公開：GitHub Pages を有効にしてもらう必要あり（https://kenji111w-tech.github.io/unkan-rpg/ 予定）。
