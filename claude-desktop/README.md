# Melty Pink for Claude Desktop (Code Tab)

Claude Desktop の **Code タブ**（ローカルセッション）向け公式プラグインです。
Chrome テーマ「Pink Aura」の配色をベースにしたパステルピンク＆ローズオーラの背景とフロストガラスパネルを適用します。

## 収録バリアント

- **`melty-pink`**（デフォルト）：`#F8E6F0` フロストガラス＋パステルピンク＆ローズオーラ
- **`melty-pink-milk`**：`#FDF5F9` ミルキーホワイト寄りフロストガラス＋淡いローズオーラ

## 使い方

### 1. ローカルプラグインとして読み込む

Claude Code / Claude Desktop のプラグインコマンドで `claude-desktop/` ディレクトリを読み込みます（または `--plugin-dir` で指定）：

```bash
claude --plugin-dir /Users/arakaki.yusuke/dev/personal/MusubiColors/claude-desktop
```

ローカルマーケットプレイスとして永続インストールする場合は、Claude Code 内でプラグインとして追加・有効化します。有効化するとセッション開始時に自動で **`Melty Pink`** が適用されます。

### 2. コマンドでの切り替え

- `/melty-pink`（または `/melty-pink default`）：Melty Pink を適用
- `/melty-pink milk`：Melty Pink Milk に切り替え
- `/melty-pink off`：テーマを解除
- `/melty-pink status`：現在の適用状態を確認

---

## （任意）UI 全体の色トークン（ボタン・テキスト・サイドバー）まで `Melty Pink` に統一する

Claude Code v2.1.324+ では、Claude Code 本体内蔵の `make-colors.js` ヘルパーを使って `$.theme.set({ colors, backdrop })` でアプリ UI の色トークンまで一括変更できます。

Claude Desktop の Code タブ上でこのリポジトリを開き、以下をそのまま伝えると、内蔵の `make-colors.js` を `claude-desktop/hooks/` にコピーして `register.tsx` の `$.theme.set` に `colors` を組み込めます：

> `claude-desktop/hooks/` に内蔵 `plugin-authoring` スキルの `make-colors.js` と `make-colors.d.ts` をコピーし、`register.tsx` の `$.theme.set` に以下の Melty Pink ライトパレット（`colors`）も一緒に渡すようにして：
> - `label`: `Melty Pink`
> - `light.gray.anchors`:
>   - `surface-0`: `#F0CDDF`（ベースキャンバス・最暗面）
>   - `surface-1`: `#F4DCE9`（カード・パネル）
>   - `surface-2`: `#F8E6F0`（メインサーフェス）
>   - `surface-3`: `#FFFFFF`（浮き上がるメニュー・最明面）
>   - `text-primary`: `#3C1428`
>   - `text-muted`: `#6E4658`
> - `roles`:
>   - `accent`: `#8C465F`
>   - `danger`: `#C2314B`
>   - `success`: `#29734E`
>   - `warning`: `#8E5F0E`
>   - `pro`: `#7C3F8C`
