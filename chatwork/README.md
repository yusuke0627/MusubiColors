# MusubiColors — Melty Pink for Chatwork

ブラウザ版 **Chatwork**（`www.chatwork.com` / KDDI Chatwork `kcw.kddi.ne.jp`）向けの **Melty Pink** カスタム CSS テーマ Chrome 拡張機能（Manifest V3 / ビルド不要）です。

> **Note**: デスクトップ版 `Chatwork.app`（Electron 製・ASAR 整合性検証付き）にはブラウザ拡張を読み込めないため、Chrome / Chromium 系ブラウザ（PWA 含む）での Chatwork 向けです。また、Chatwork 本体の **公式ライトモード** を前提としています（公式ダークモード時は自動で適用を控えます）。

## バリアント

| テーマ名 | タイムライン背景 | サイドバー / 右ペイン | グローバルヘッダー | 特徴 |
| :--- | :--- | :--- | :--- | :--- |
| **Melty Pink** | `#f8e6f0` | `#f2d7e4` | `#f0b4c8` | Chrome テーマ「Pink Aura」忠実版のパステルピンク |
| **Melty Pink Milk** | `#fdf5f9` | `#f6e4ee` | `#f2c0d2` | より白寄りのミルキーピンクを採用した長時間作業向け |
| **Off** | — | — | — | Chatwork デフォルト表示へ即座に復帰 |

## 導入方法（Chrome / Chromium 系）

ビルド不要（Zero-build）なので、このリポジトリを取得してすぐ読み込めます。

1. Chrome で `chrome://extensions/` を開く
2. 右上の **デベロッパー モード** を ON にする
3. **パッケージ化されていない拡張機能を読み込む** をクリックし、本リポジトリ内の `chatwork/` フォルダを選択する
4. Chatwork（`https://www.chatwork.com/` または `https://kcw.kddi.ne.jp/`）を開き、本体の表示設定が **ライトモード** になっていることを確認する
5. ツールバーの **Melty Pink** アイコンをクリックして、`Melty Pink` / `Melty Pink Milk` / `Off` をリロード不要で切り替えられます（設定は `chrome.storage.sync` で同期）

## Stylus 等への流用について

テーマの CSS は [themes/](themes/) 配下に独立して配置しています。

- [themes/tokens-melty-pink.css](themes/tokens-melty-pink.css)（忠実版トークン）
- [themes/tokens-melty-pink-milk.css](themes/tokens-melty-pink-milk.css)（白寄り版トークン）
- [themes/chatwork-melty-pink.css](themes/chatwork-melty-pink.css)（Chatwork 向け共通スタイル本体）

Stylus などで直接使いたい場合は、使いたいバリアントのトークン CSS と共通スタイル本体をまとめて貼り付け、セレクタの `[data-musubi-theme="..."]` / `[data-musubi-theme]` を外すだけで利用できます。

## ファイル構成

```text
chatwork/
├── manifest.json                 # Manifest V3 定義
├── content.js                    # テーマ適用・即時同期・公式ダークモード自動検知
├── popup.html                    # テーマ切替ポップアップ UI
├── popup.css                     # ポップアップ用 Melty Pink スタイル
├── popup.js                      # ポップアップ制御
├── themes/
│   ├── tokens-melty-pink.css      # Melty Pink トークン定義
│   ├── tokens-melty-pink-milk.css # Melty Pink Milk トークン定義
│   └── chatwork-melty-pink.css    # Chatwork 公式変数＆安定 ID 向けスタイル
├── icons/
│   ├── icon-16.png
│   ├── icon-48.png
│   └── icon-128.png
└── README.md
```
