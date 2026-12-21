# mirai-app-policies

MirAI のアプリのプライバシーポリシーを公開するためのリポジトリです（GitHub Pages）。
アプリのコードはここには置きません。

## 公開ページ

- 一覧：https://makemirai.github.io/mirai-app-policies/
- MADO：https://makemirai.github.io/mirai-app-policies/mado/privacy/

## 構成

| 場所 | 中身 |
| --- | --- |
| `<アプリ>/privacy-policy.md` | ポリシーの原文（ここを直す） |
| `<アプリ>/privacy/index.html` | 公開用ページ（`tools/build.py` で作る） |
| `assets/` | 見た目（CSS）とアプリのアイコン |
| `index.html` | アプリの一覧 |

## アプリを増やすとき

1. `<アプリ>/privacy-policy.md` を書く（アプリの権限・保存・外部通信の実際に合わせる）
2. `tools/build.py` の `APPS` に追加して `python tools/build.py`
3. `index.html` の一覧に追加する
4. Google Play の「データ セーフティ」申告と食い違いがないか確かめる
