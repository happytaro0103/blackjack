# ブラックジャック基本戦略トレーナー

ブラックジャックの基本戦略（ベーシックストラテジー）を問題形式で練習できるWebアプリと、基本戦略の解説ページです。

公開URL: https://happytaro0103.github.io/blackjack-trainer/

## 主な機能
- ハード・ソフト・ペアの問題をランダムに出題し、正解と理由を表示
- ハウスルール（S17/H17、DAS、サレンダー、ダブルダウン制限）に合わせて正解・戦略表が切り替わる（4〜8デッキ用）
- 忘却曲線に基づく復習（数問後に出し直し → 1・3・7・14・30日後に確認）
- 成績・復習リストは端末内に保存（エクスポート／インポート可）
- PWA対応（ホーム画面に追加・オフライン利用）
- 日本語・English・Español・繁體中文の切り替え（フッターの地球儀マークから選択。初回は端末の言語に合わせて表示し、選んだ言語を記憶）

## ファイル構成
- `index.html` … トレーナー本体（HTML・CSS・JavaScript を1ファイルに格納）
- `guide.html` ほか解説ページ6つ、共通スタイル `guide.css`
- `privacy-policy.html`、`contact.html`
- `en/`・`es/`・`zh-hant/` … 解説ページ・プライバシーポリシー・お問い合わせの各言語版（トレーナーは `/?lang=en` などで言語を指定）
- `sw.js`、`manifest.webmanifest` … PWA用
- `sitemap.xml`
- `tools/` … 解説ページ・プライバシーポリシー・お問い合わせ（4言語×8ページ）と sitemap を生成する仕組み。本文を直したら `python3 tools/build_pages.py` で全ページを作り直す

※ `ads.txt` と `robots.txt` はドメイン直下に置く必要があるため、[happytaro0103.github.io](https://github.com/happytaro0103/happytaro0103.github.io) リポジトリで管理しています。
