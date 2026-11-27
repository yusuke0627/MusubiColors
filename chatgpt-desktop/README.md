# MusubiColors — Melty Pink for ChatGPT Desktop App

統合版 **ChatGPT デスクトップアプリ（macOS / `com.openai.codex`）** の公式カスタムテーマインポート機能（`codex-theme-v1:` 形式）に対応した **Melty Pink** カラースキーマです。

> **Note**: 旧ネイティブ版 `ChatGPT (Classic).app` ではなく、Appearance のカスタムテーマインポートを備えた統合版 `ChatGPT.app`（Codex 統合版）向けです。

## バリアント

| テーマ名 | Surface | Ink | Accent | Code Theme | 特徴 |
| :--- | :--- | :--- | :--- | :--- | :--- |
| **Melty Pink** | `#f8e6f0` | `#3c1428` | `#8c465f` | `rose-pine` | Chrome テーマの `ntp_background` を忠実に再現したパステルピンク版 |
| **Melty Pink Milk** | `#fdf5f9` | `#3c1428` | `#8c465f` | `rose-pine` | より白寄りのミルキーピンクを採用した長時間作業向けバリアント |

- `semanticColors`: `diffAdded: #29734e`, `diffRemoved: #c2314b`, `skill: #9e2a5c`
- `opaqueWindows: false`（macOS ウィンドウの半透明サイドバーを活かした仕上げ）
- `accentSource: "custom"`（アカウント側の既定アクセント同期による上書きを防止）

## 導入方法

### 1. インポート文字列をコピー

#### Melty Pink（忠実版）

```text
codex-theme-v1:{"codeThemeId":"rose-pine","theme":{"accent":"#8c465f","accentSource":"custom","contrast":45,"fonts":{"code":null,"ui":null},"ink":"#3c1428","opaqueWindows":false,"semanticColors":{"diffAdded":"#29734e","diffRemoved":"#c2314b","skill":"#9e2a5c"},"surface":"#f8e6f0"},"variant":"light"}
```

CLI からクリップボードへコピーする場合：

```bash
tr -d '\n' < chatgpt-desktop/themes/melty-pink.codex-theme | pbcopy
```

#### Melty Pink Milk（白寄りバリアント）

```text
codex-theme-v1:{"codeThemeId":"rose-pine","theme":{"accent":"#8c465f","accentSource":"custom","contrast":45,"fonts":{"code":null,"ui":null},"ink":"#3c1428","opaqueWindows":false,"semanticColors":{"diffAdded":"#29734e","diffRemoved":"#c2314b","skill":"#9e2a5c"},"surface":"#fdf5f9"},"variant":"light"}
```

CLI からクリップボードへコピーする場合：

```bash
tr -d '\n' < chatgpt-desktop/themes/melty-pink-milk.codex-theme | pbcopy
```

### 2. ChatGPT デスクトップアプリにインポート

1. **ChatGPT.app** を開き、**Settings (`Cmd + ,`) → Appearance** を開く
2. **Appearance** が `Light`（または `System` でライトモード時）になっていることを確認
3. **Light テーマ** の **Import** をクリックし、コピーした `codex-theme-v1:...` 文字列をそのまま貼り付けて適用

> **Tip**: Light スロットにのみインポート可能です（`variant: "light"`）。コードハイライトは `rose-pine`（Rose Pine Dawn）をベースにしていますが、好みで `catppuccin` や `github` へ変更しても使えます。

## ファイル構成

```text
chatgpt-desktop/
├── themes/
│   ├── melty-pink.json              # Melty Pink（忠実版・整形済み JSON）
│   ├── melty-pink.codex-theme       # Melty Pink インポート用 1 行文字列
│   ├── melty-pink-milk.json         # Melty Pink Milk（白寄り版・整形済み JSON）
│   └── melty-pink-milk.codex-theme  # Melty Pink Milk インポート用 1 行文字列
└── README.md
```
