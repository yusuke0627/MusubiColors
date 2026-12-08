# MusubiColors — Melty Pink for Ghostty / Superlogical Rex

**Ghostty** および Ghostty テーマ互換の **Superlogical Rex**（`libghostty` ベース）向けの **Melty Pink** カラースキーマです。

## バリアント

| テーマファイル | Background | Foreground | Cursor | Selection | 特徴 |
| :--- | :--- | :--- | :--- | :--- | :--- |
| **`melty-pink`** | `#f8e6f0` | `#3c1428` | `#8c465f` | `#f0b4c8` | Chrome テーマの `ntp_background` を忠実に再現したパステルピンク版 |
| **`melty-pink-milk`** | `#fdf5f9` | `#3c1428` | `#8c465f` | `#f0b4c8` | より白寄りのミルキーピンクを採用した長時間作業向けバリアント |

## 導入方法

### Ghostty

テーマファイルを `~/.config/ghostty/themes/` にコピーします。

```bash
mkdir -p ~/.config/ghostty/themes
cp ghostty/themes/melty-pink ~/.config/ghostty/themes/melty-pink
cp ghostty/themes/melty-pink-milk ~/.config/ghostty/themes/melty-pink-milk
```

`~/.config/ghostty/config`（または `~/.config/ghostty/config.ghostty`）に以下を追記してリロード（`Cmd + Shift + ,`）します。

```ini
theme = melty-pink
# または白寄りバリアント:
# theme = melty-pink-milk
```

### Superlogical Rex

Rex は Ghostty 形式のテーマファイルをそのままインポートできます。

1. 上記と同様に `~/.config/ghostty/themes/` へコピー（またはリポジトリ内の `ghostty/themes/` を直接参照）
2. Rex を開き、コマンドパレット（`Cmd + Shift + P`）から **Import Theme**（または **Settings → Themes → Import**）を選択
3. `melty-pink` または `melty-pink-milk` ファイルを選択してインポート
4. ライトモードのテーマとして選択して適用

## テスト

`palette/melty-pink.json` との整合性と Ghostty テーマ構文を検証できます。

```bash
python3 -m unittest ghostty/test_themes.py
```

## ファイル構成

```text
ghostty/
├── themes/
│   ├── melty-pink       # Melty Pink（忠実版）
│   └── melty-pink-milk  # Melty Pink Milk（白寄り版）
├── test_themes.py       # 構文・パレット整合性テスト
└── README.md
```
