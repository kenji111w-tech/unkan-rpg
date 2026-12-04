# 用語チェック：会話（授業）の中で、用語が説明される前に使われていないかを調べる
import json, sys
w = json.load(open('data/world.json'))
TOWNS = ['J1','J2','J3','J4','J5','S1','S2','D1','D2','D3','R1','R2','R3','P1','P2']
keys = sorted(w['stages'], key=lambda s: (TOWNS.index(s.split('-')[0]), 9 if s.endswith('boss') else int(s.split('-')[1])))
# 用語 → その意味を説明するステージ（そこより前に出てきたら警告）
DEF = {
 '運行記録計': 'J2-3', '運転者等台帳': 'J2-3', '適性診断': 'J2-3', '整備管理者': 'S2-2', '拘束時間': 'R2-1', '休息期間': 'R2-3', '連続運転時間': 'R3-1', '分割休息': 'R3-3', '空走距離': 'P1-1', '内輪差': 'P1-2',
}
bad = 0
for term, dk in DEF.items():
    di = keys.index(dk)
    for k in keys[:di]:
        for L in (w['stages'][k].get('lesson') or []):
            t = L[1] if isinstance(L, list) else L
            if term in t:
                print(f'説明前に使用：「{term}」 {k}（説明は{dk}）: {t[:60]}'); bad += 1
    # 説明するステージに用語が本当に出てくるか
    if not any(term in (L[1] if isinstance(L, list) else L) for L in (w['stages'][dk].get('lesson') or [])):
        print(f'説明ステージに用語がない：「{term}」 {dk}'); bad += 1
print('用語の先出し：', bad)
sys.exit(1 if bad else 0)
