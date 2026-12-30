# 『正規表現は、なぜ読めないのか』のコード

メタ文字・量指定子・グループから先読みまで　Python・JavaScript・VS Code で全問確かめる正規表現ドリル

Time & Compound Lab の本『正規表現は、なぜ読めないのか』（ルカ・デュポーズ）に載っているコードの全部です。

## 手に入れ方

- 緑の「Code」ボタン →「Download ZIP」で、まとめて手に入ります。
- git を使うなら：`git clone https://github.com/time-compound-lab/regex-drill.git`

## 動かし方

必要なもの：Python 3.11 以上（3.12.16 で確認）か、Node.js（26.13.1 で確認）。追加で入れるものはありません。redos.py は両方を使います

例：

```
python3 atari.py '\d+(?=円)' 'りんご120円、3個で350円'
node atari.mjs '\d+(?=円)' 'りんご120円、3個で350円'
```

## フォルダ

`atari.py` と `atari.mjs` は、式と文章を渡すと、当たった所に印を付けて見せる小さな道具です。`problems.json` は、本の 100 問の式・文章と、四つの検索（Python・JavaScript・VS Code のファイル内・VS Code のフォルダー）の結果です。`redos.py` は、第11章の時間を測るコードです。

## 使ってよい範囲

MIT ライセンスです。自由に写し、直し、使ってください。
