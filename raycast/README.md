# MusubiColors — Melty Pink for Raycast

macOS ランチャー **Raycast** の公式カスタムテーマ（Theme Studio JSON / `raycast://theme` ディープリンク）に対応した **Melty Pink** カラースキーマです。

> **Note**: Raycast でカスタムテーマをインポート・適用するには **Raycast Pro** サブスクリプションが必要です。

## バリアント

| テーマ名 | Background | Background Secondary | Text | Selection | Loader | 特徴 |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| **Melty Pink** | `#F8E6F0` | `#F0CDDF` | `#3C1428` | `#8C465F` | `#9E2A5C` | Chrome テーマの `ntp_background`〜`toolbar` を活かしたほんのりパステルピンクのソフトグラデーション版 |
| **Melty Pink Milk** | `#FDF5F9` | `#F8E6F0` | `#3C1428` | `#8C465F` | `#9E2A5C` | より白寄りのミルキーピンクから柔らかなピンクへ移ろう長時間作業向けバリアント |

- `selection`（`#8C465F`）は Raycast 側で約 10% の低不透明度で背景へ合成される仕様に合わせ、選択行の視認性と世界観を両立するアクセントローズを採用しています。
- サポートカラー（7色）は `palette/melty-pink.json` と統一しています：
  - `red`: `#C2314B` / `orange`: `#B8562F` / `yellow`: `#8E5F0E` / `green`: `#29734E` / `blue`: `#3462A8` / `purple`: `#7C3F8C` / `magenta`: `#9E2A5C`

## 導入方法

### 方法 1: CLI からワンコマンドで直接インポート（おすすめ）

`raycast://theme` ディープリンクを開くと、Raycast の **Theme Studio** にテーマがそのまま取り込まれます。

```bash
# Melty Pink（忠実版）
open "$(cat raycast/themes/melty-pink.raycast-url)"

# Melty Pink Milk（白寄りバリアント）
open "$(cat raycast/themes/melty-pink-milk.raycast-url)"
```

インポート後、Raycast の **Settings (`Cmd + ,`) → Appearance → Theme** から **`Melty Pink`** または **`Melty Pink Milk`** を選択してください。

### 方法 2: Theme Studio 互換 JSON を利用する

`raycast/themes/*.json` は Raycast 公式の **Theme Studio / Theme Explorer (`raycast/ray-so`)** と完全互換の JSON 形式です。クリップボードへコピーして共有・インポートに利用できます。

```bash
# Melty Pink（忠実版）の JSON をコピー
pbcopy < raycast/themes/melty-pink.json

# Melty Pink Milk（白寄り版）の JSON をコピー
pbcopy < raycast/themes/melty-pink-milk.json
```

## ファイル構成

```text
raycast/
├── themes/
│   ├── melty-pink.json              # Melty Pink テーマ JSON（Theme Studio 互換）
│   ├── melty-pink.raycast-url       # Melty Pink インポート用 raycast://theme URL
│   ├── melty-pink-milk.json         # Melty Pink Milk テーマ JSON（Theme Studio 互換）
│   └── melty-pink-milk.raycast-url  # Melty Pink Milk インポート用 raycast://theme URL
├── test_themes.py                   # スキーマ・パレット整合性・コントラスト・URL 検証テスト
└── README.md
```

## 検証テスト

```bash
python3 -m unittest -v raycast/test_themes.py
```
