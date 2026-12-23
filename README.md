# MusubiColors — Melty Pink

**Melty Pink** は開発ツール向けにポート・拡張したパステルピンクのライトカラースキーマです。
Zed, Herdr App, Claude Desktop(Codeタブ), ChatGPT Desktop App, Ghostty / Superlogical Rex, Orca Agent, Raycast, Chatwork（ブラウザ版）に対応しています。

## 対応アプリ

- **Zed** (`zed/themes/melty-pink.json`)
  - `Melty Pink`：Chrome の `ntp_background`（`#F8E6F0`）をそのままエディタ背景に採用した忠実版
  - `Melty Pink Milk`：より白寄りのミルキーピンク（`#FDF5F9`）を採用した長時間コーディング向けバリアント
- **Herdr App (`herdr-app`)** (`herdr-app/themes/`)
  - `melty-pink.json`：ターミナル背景 `#F8E6F0` の忠実版
  - `melty-pink-milk.json`：ターミナル背景 `#FDF5F9` のミルキーホワイト寄り版
- **Claude Desktop — Code タブ** (`claude-desktop/`)
  - 公式 Mod API（`$.theme.set` + `Backdrop`）によるパステルピンク＆ローズオーラ背景＋フロストガラスプラグイン（`Melty Pink` / `Melty Pink Milk`）
- **ChatGPT Desktop App** (`chatgpt-desktop/`)
  - 公式カスタムテーマインポート（`codex-theme-v1:`）対応テーマ（`Melty Pink` / `Melty Pink Milk`、`codeThemeId: "rose-pine"`）
- **Ghostty / Superlogical Rex** (`ghostty/`)
  - `melty-pink`：ターミナル背景 `#F8E6F0` の忠実版（Ghostty テーマ形式）
  - `melty-pink-milk`：ターミナル背景 `#FDF5F9` のミルキーホワイト寄り版
- **Orca Agent (`stablyai/orca`)** (`orca-plugin.json`, `themes/`, `terminal-themes/`)
  - データ専用テーマプラグイン（Manifest v2 / `execution: "data"`）として Git URL から直接インストール可能
  - `Melty Pink` / `Melty Pink Milk` のアプリ UI（Appearance + Monaco エディタ）およびターミナル（16色 ANSI）の両方に対応
- **Raycast** (`raycast/`)
  - 公式カスタムテーマ（Theme Studio JSON / `raycast://theme` ディープリンク）に対応（`Melty Pink` / `Melty Pink Milk`）
  - 上下ソフトグラデーション背景（`#F8E6F0` → `#F0CDDF` / `#FDF5F9` → `#F8E6F0`）と 10% 合成でも視認しやすいローズ系選択ハイライトを採用（※カスタムテーマ適用には Raycast Pro が必要）
- **Chatwork（ブラウザ版）** (`chatwork/`)
  - Zero-build の Manifest V3 Chrome 拡張機能（`Melty Pink` / `Melty Pink Milk` / `Off` 即時切替・公式ライトモード前提＆ダーク自動ガード）

## カラーパレット

### ベース＆サーフェス（Chrome テーマ抽出値）

| 用途 | 元キー | HEX |
| :--- | :--- | :--- |
| Frame / Selected | `frame` | `#F0B4C8` |
| Border / Strong Rose | `frame_incognito` | `#DCA0B4` |
| Mid Rose / Hover | `frame_incognito_inactive` | `#EBC3D7` |
| Toolbar / Sidebar (`chrome`) | `toolbar` | `#F0CDDF` |
| Inactive Frame | `frame_inactive` | `#F0D7E1` |
| Element / Canvas | `omnibox_background` | `#F2D7E4` |
| Main Background | `ntp_background` | `#F8E6F0` |
| Active Tab / Raised | `tab_selected` | `#FFFFFF` |
| Accent / Cursor / Icon | `toolbar_button_icon` | `#8C465F` |
| Primary Text | `omnibox_text` | `#3C1428` |

### セマンティック＆シンタックス（拡張パレット）

| Role | HEX |
| :--- | :--- |
| Rose / Keyword / Magenta | `#9E2A5C` |
| Mauve / Type | `#7C3F8C` |
| Red / Error / Blocked | `#C2314B` |
| Peach / Number / Constant | `#B8562F` |
| Yellow / Warning / Working | `#8E5F0E` |
| Green / String / Done | `#29734E` |
| Teal / Escape / Cyan | `#1B6E70` |
| Blue / Function / Link | `#3462A8` |

## 導入方法

### Zed

```bash
mkdir -p ~/.config/zed/themes
cp zed/themes/melty-pink.json ~/.config/zed/themes/melty-pink.json
```

Zed のテーマセレクター（`Cmd+K Cmd+T`）から **`Melty Pink`** または **`Melty Pink Milk`** を選択するか、`~/.config/zed/settings.json` で指定します。

```json
{
  "theme": {
    "mode": "light",
    "light": "Melty Pink"
  }
}
```

### Herdr App (`herdr-app`)

```bash
mkdir -p ~/.config/herdr-app/themes
cp herdr-app/themes/melty-pink.json ~/.config/herdr-app/themes/
cp herdr-app/themes/melty-pink-milk.json ~/.config/herdr-app/themes/
```

`~/.config/herdr-app/settings.json` に指定するか、コマンドから切り替えます：

```bash
herdr-app do app.theme '{"name":"melty-pink"}'
```

### Claude Desktop（Code タブ）

詳細は [claude-desktop/README.md](claude-desktop/README.md) を参照してください。
`claude-desktop/` をローカルプラグインとして読み込み、`/melty-pink`（または `/melty-pink milk` / `/melty-pink off`）で切り替えられます。

### ChatGPT Desktop App

詳細は [chatgpt-desktop/README.md](chatgpt-desktop/README.md) を参照してください。
以下のコマンドでインポート用文字列（`codex-theme-v1:`）をコピーし、**ChatGPT.app → Settings (`Cmd + ,`) → Appearance → Light → Import** に貼り付けて適用します。

```bash
# Melty Pink（忠実版）
tr -d '\n' < chatgpt-desktop/themes/melty-pink.codex-theme | pbcopy

# Melty Pink Milk（白寄りバリアント）
tr -d '\n' < chatgpt-desktop/themes/melty-pink-milk.codex-theme | pbcopy
```

### Ghostty / Superlogical Rex

詳細は [ghostty/README.md](ghostty/README.md) を参照してください。

```bash
mkdir -p ~/.config/ghostty/themes
cp ghostty/themes/melty-pink ~/.config/ghostty/themes/
cp ghostty/themes/melty-pink-milk ~/.config/ghostty/themes/
```

- **Ghostty**：`~/.config/ghostty/config` に `theme = melty-pink`（または `melty-pink-milk`）を追記します。
- **Superlogical Rex**：コマンドパレット（`Cmd + Shift + P`）から **Import Theme** を開き、`~/.config/ghostty/themes/melty-pink`（または `melty-pink-milk`）を読み込みます。

### Orca Agent (`stablyai/orca`)

リポジトリルートに `orca-plugin.json` を配置しているため、Git URL からそのままプラグインとしてインストールできます。

```bash
orca plugin install https://github.com/yusuke0627/MusubiColors
```

または Orca の **Settings → Plugins → Install from Git URL** に `https://github.com/yusuke0627/MusubiColors` を入力してインストールします。
インストール後、以下から **`Melty Pink`** または **`Melty Pink Milk`** を選択してください。

- **アプリ UI / エディタ**：**Settings → Appearance → Light theme**（必要に応じて **Light editor theme**）
- **ターミナル**：**Settings → Terminal → Light theme**

### Raycast

詳細は [raycast/README.md](raycast/README.md) を参照してください（※カスタムテーマ適用には Raycast Pro が必要です）。
以下のコマンドで `raycast://theme` インポート URL を開くと、Raycast へ直接テーマを取り込めます。

```bash
# Melty Pink（忠実版）
open "$(cat raycast/themes/melty-pink.raycast-url)"

# Melty Pink Milk（白寄りバリアント）
open "$(cat raycast/themes/melty-pink-milk.raycast-url)"
```

### Chatwork（ブラウザ版 Chrome 拡張）

詳細は [chatwork/README.md](chatwork/README.md) を参照してください。
Chrome で `chrome://extensions/` を開いてデベロッパーモードを ON にし、**「パッケージ化されていない拡張機能を読み込む」** から `chatwork/` フォルダを選択するだけで導入できます（`www.chatwork.com` / `kcw.kddi.ne.jp` 対応・公式ライトモード前提）。

## ディレクトリ構成

```text
MusubiColors/
├── orca-plugin.json                 # Orca Agent データ専用テーマプラグインマニフェスト (v2)
├── themes/
│   ├── melty-pink.json              # Orca アプリ UI + Monaco エディタテーマ (忠実版)
│   └── melty-pink-milk.json         # Orca アプリ UI + Monaco エディタテーマ (白寄り版)
├── terminal-themes/
│   ├── melty-pink.json              # Orca ターミナルテーマ (忠実版)
│   └── melty-pink-milk.json         # Orca ターミナルテーマ (白寄り版)
├── tests/
│   └── test_orca_plugin.py          # Orca プラグインのスキーマ・コントラスト検証テスト
├── palette/
│   └── melty-pink.json              # 抽出元カラー＋拡張パレットのソース定義
├── zed/
│   ├── extension.toml               # Zed Extension メタデータ
│   └── themes/
│       └── melty-pink.json          # Zed テーマファイル (v0.2.0 schema)
├── herdr-app/
│   └── themes/
│       ├── melty-pink.json          # Herdr App テーマ (忠実版)
│       └── melty-pink-milk.json     # Herdr App テーマ (ミルキーホワイト寄り版)
├── claude-desktop/
│   ├── .claude-plugin/
│   │   └── plugin.json              # Claude Desktop 公式プラグイン定義
│   ├── hooks/
│   │   ├── hooks.json
│   │   ├── register.tsx             # $.theme.set / Backdrop / /melty-pink コマンド
│   │   └── scenes.ts                # Melty Pink / Milk パステルオーラ SVG シーン
│   └── README.md
├── chatgpt-desktop/
│   ├── themes/
│   │   ├── melty-pink.json          # ChatGPT Desktop テーマ定義 (忠実版)
│   │   ├── melty-pink.codex-theme   # インポート文字列 (忠実版)
│   │   ├── melty-pink-milk.json     # ChatGPT Desktop テーマ定義 (白寄り版)
│   │   └── melty-pink-milk.codex-theme # インポート文字列 (白寄り版)
│   └── README.md
├── ghostty/
│   ├── themes/
│   │   ├── melty-pink               # Ghostty / Rex テーマ (忠実版)
│   │   └── melty-pink-milk          # Ghostty / Rex テーマ (ミルキーホワイト寄り版)
│   ├── test_themes.py               # 構文・パレット整合性テスト
│   └── README.md
├── raycast/
│   ├── themes/
│   │   ├── melty-pink.json          # Raycast テーマ JSON (忠実版)
│   │   ├── melty-pink.raycast-url   # Raycast インポート用 URL (忠実版)
│   │   ├── melty-pink-milk.json     # Raycast テーマ JSON (白寄り版)
│   │   └── melty-pink-milk.raycast-url # Raycast インポート用 URL (白寄り版)
│   ├── test_themes.py               # スキーマ・パレット整合性・URL 検証テスト
│   └── README.md
├── chatwork/
│   ├── manifest.json                # Chrome 拡張機能 (Manifest V3)
│   ├── content.js                   # テーマ適用・同期・Dark 自動検知
│   ├── popup.html / popup.css / popup.js # テーマ切替ポップアップ
│   ├── themes/                      # Melty Pink / Milk CSS トークン＆共通スタイル
│   ├── icons/                       # パステルピンク PNG アイコン (16/48/128px)
│   ├── test_extension.py            # マニフェスト・スコープ・パレット整合性テスト
│   └── README.md
└── README.md
```
