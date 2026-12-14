"""Orca Agent 向けデータ専用テーマプラグインのマニフェスト・テーマ定義・コントラスト制約を検証するテスト。"""

from __future__ import annotations

import json
import re
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
MANIFEST_PATH = ROOT / "orca-plugin.json"
PALETTE_PATH = ROOT / "palette" / "melty-pink.json"

MAX_THEME_FILE_BYTES = 16 * 1024
HEX6_RE = re.compile(r"^#[0-9a-fA-F]{6}$")
HEX8_RE = re.compile(r"^#[0-9a-fA-F]{8}$")
KEBAB_ID_RE = re.compile(r"^[a-z0-9]+(?:-[a-z0-9]+)*$")
SEMVER_RE = re.compile(r"^\d+\.\d+\.\d+$")

# Orca 公式仕様（plugin-theme-tokens.md）で許可されている公開 CSS トークン一覧
ALLOWED_APP_TOKENS = {
    "--background",
    "--editor-surface",
    "--foreground",
    "--card",
    "--card-foreground",
    "--popover",
    "--popover-foreground",
    "--primary",
    "--primary-foreground",
    "--secondary",
    "--secondary-foreground",
    "--muted",
    "--muted-foreground",
    "--accent",
    "--accent-foreground",
    "--border",
    "--floating-border",
    "--menu-separator",
    "--input",
    "--ring",
    "--chart-1",
    "--chart-2",
    "--chart-3",
    "--chart-4",
    "--chart-5",
    "--sidebar",
    "--sidebar-foreground",
    "--sidebar-primary",
    "--sidebar-primary-foreground",
    "--sidebar-accent",
    "--sidebar-accent-foreground",
    "--sidebar-border",
    "--sidebar-ring",
    "--worktree-sidebar",
    "--worktree-sidebar-foreground",
    "--worktree-sidebar-accent",
    "--worktree-sidebar-accent-foreground",
    "--worktree-sidebar-border",
    "--worktree-sidebar-section-divider",
    "--worktree-sidebar-ring",
    "--worktree-sidebar-active",
    "--worktree-sidebar-active-border",
    "--host-badge",
    "--host-badge-foreground",
    "--tab-bar",
    "--tab-active",
    "--tab-active-foreground",
    "--tab-active-indicator",
    "--tab-inactive",
    "--tab-inactive-foreground",
    "--split-divider",
    "--split-divider-hover",
    "--chat-user-message",
    "--chat-bold-foreground",
    "--chat-muted-foreground",
    "--chat-inline-code",
    "--chat-inline-code-foreground",
    "--chat-inline-code-border",
    "--chat-code-block",
    "--chat-selection",
    "--chat-selection-foreground",
    "--text-link",
    "--theme-accent-foreground",
    "--editor-selection",
    "--diff-added",
    "--diff-added-background",
    "--diff-added-emphasis",
    "--diff-added-gutter",
    "--diff-removed",
    "--diff-removed-background",
    "--diff-removed-emphasis",
    "--diff-removed-gutter",
    "--git-decoration-added",
    "--git-decoration-modified",
    "--git-decoration-deleted",
    "--git-decoration-renamed",
    "--git-decoration-untracked",
    "--git-decoration-copied",
    "--git-decoration-ignored",
}

# 半透明（#RRGGBBAA）が仕様上許可されているサーフェストークン
TRANSLUCENT_ALLOWED_TOKENS = {
    "--worktree-sidebar-active",
    "--host-badge",
    "--chat-user-message",
    "--chat-inline-code",
    "--chat-code-block",
    "--chat-selection",
    "--editor-selection",
    "--diff-added-background",
    "--diff-added-emphasis",
    "--diff-added-gutter",
    "--diff-removed-background",
    "--diff-removed-emphasis",
    "--diff-removed-gutter",
}

ALLOWED_FONT_STYLES = {"italic", "bold", "underline", "strikethrough"}

# ターミナルテーマキーと palette/melty-pink.json の ansi キーの対応表
TERMINAL_ANSI_MAPPING = {
    "black": "black",
    "red": "red",
    "green": "green",
    "yellow": "yellow",
    "blue": "blue",
    "magenta": "magenta",
    "cyan": "cyan",
    "white": "white",
    "brightBlack": "bright_black",
    "brightRed": "bright_red",
    "brightGreen": "bright_green",
    "brightYellow": "bright_yellow",
    "brightBlue": "bright_blue",
    "brightMagenta": "bright_magenta",
    "brightCyan": "bright_cyan",
    "brightWhite": "bright_white",
}

EXPECTED_VARIANTS = {
    "melty-pink": "canvas",
    "melty-pink-milk": "milk",
}


def parse_hex_rgba(color: str) -> tuple[float, float, float, float]:
    """#RRGGBB または #RRGGBBAA を (r, g, b, a)（各 0.0〜1.0）へ変換する。"""
    raw = color.lstrip("#")
    r = int(raw[0:2], 16) / 255.0
    g = int(raw[2:4], 16) / 255.0
    b = int(raw[4:6], 16) / 255.0
    a = int(raw[6:8], 16) / 255.0 if len(raw) == 8 else 1.0
    return r, g, b, a


def composite_over(fg_hex: str, bg_hex: str) -> tuple[float, float, float]:
    """半透明カラーを不透明背景へアルファ合成した RGB を返す。"""
    fr, fg, fb, fa = parse_hex_rgba(fg_hex)
    br, bg, bb, _ = parse_hex_rgba(bg_hex)
    return (
        fr * fa + br * (1.0 - fa),
        fg * fa + bg * (1.0 - fa),
        fb * fa + bb * (1.0 - fa),
    )


def relative_luminance(rgb: tuple[float, float, float]) -> float:
    """WCAG 2.1 の相対輝度を計算する。"""
    def linearize(channel: float) -> float:
        return channel / 12.92 if channel <= 0.03928 else ((channel + 0.055) / 1.055) ** 2.4

    r, g, b = (linearize(c) for c in rgb)
    return 0.2126 * r + 0.7152 * g + 0.0722 * b


def contrast_ratio(rgb1: tuple[float, float, float], rgb2: tuple[float, float, float]) -> float:
    """2 色間の WCAG 2.1 コントラスト比を返す。"""
    l1 = relative_luminance(rgb1)
    l2 = relative_luminance(rgb2)
    lighter, darker = max(l1, l2), min(l1, l2)
    return (lighter + 0.05) / (darker + 0.05)


class OrcaPluginTest(unittest.TestCase):
    """Orca テーマプラグイン全体の整合性とコントラスト制約を検証するテスト。"""

    @classmethod
    def setUpClass(cls) -> None:
        cls.manifest = json.loads(MANIFEST_PATH.read_text(encoding="utf-8"))
        cls.palette = json.loads(PALETTE_PATH.read_text(encoding="utf-8"))["palette"]

    def test_manifest_schema_and_contributions(self) -> None:
        """orca-plugin.json が manifest v2 / data プラグイン仕様を満たすこと。"""
        m = self.manifest
        self.assertEqual(m.get("manifestVersion"), 2)
        self.assertEqual(m.get("execution"), "data")
        self.assertRegex(m.get("id", ""), KEBAB_ID_RE)
        self.assertFalse(m["id"].startswith("orca-"), "非公式プラグインIDに orca- 接頭辞は使用不可")
        self.assertNotIn("publisher", m, "manifest v2 では非推奨の publisher を省略する")
        self.assertNotIn("pluginApi", m, "data プラグインでは pluginApi を省略する")
        self.assertRegex(m.get("version", ""), SEMVER_RE)
        self.assertEqual(m.get("capabilities"), [])
        self.assertTrue(m.get("engines", {}).get("orca", "").startswith(">="))

        contributes = m.get("contributes", {})
        self.assertEqual(set(contributes.keys()), {"themes", "terminalThemes"})

        for point in ("themes", "terminalThemes"):
            entries = contributes[point]
            self.assertEqual(
                {entry["id"] for entry in entries},
                set(EXPECTED_VARIANTS.keys()),
                f"{point} に期待するバリアントが揃っていません",
            )
            for entry in entries:
                self.assertEqual(set(entry.keys()), {"id", "title", "path"})
                self.assertRegex(entry["id"], KEBAB_ID_RE)
                self.assertTrue(entry["title"].strip())
                rel_path = entry["path"]
                self.assertFalse(rel_path.startswith("/"))
                self.assertNotIn("..", rel_path)
                file_path = ROOT / rel_path
                self.assertTrue(file_path.is_file(), f"参照ファイルが存在しません: {rel_path}")
                self.assertLessEqual(
                    file_path.stat().st_size,
                    MAX_THEME_FILE_BYTES,
                    f"{rel_path} が 16 KiB 上限を超過しています",
                )

    def test_app_themes_schema_tokens_and_contrast(self) -> None:
        """アプリ UI テーマのトークン・tokenColors・Orca コントラスト制約を検証する。"""
        for entry in self.manifest["contributes"]["themes"]:
            theme_id = entry["id"]
            surface_key = EXPECTED_VARIANTS[theme_id]
            data = json.loads((ROOT / entry["path"]).read_text(encoding="utf-8"))

            with self.subTest(theme=theme_id):
                # トップレベルキーと必須プロパティの検証
                self.assertTrue(set(data.keys()).issubset({"schemaVersion", "base", "tokens", "tokenColors"}))
                self.assertEqual(data.get("schemaVersion"), 1)
                self.assertEqual(data.get("base"), "light")

                tokens: dict[str, str] = data["tokens"]
                self.assertIn("--background", tokens)
                self.assertIn("--foreground", tokens)

                # パレット定義との基本色一致チェック
                self.assertEqual(tokens["--background"].lower(), self.palette["surfaces"][surface_key].lower())
                self.assertEqual(tokens["--editor-surface"].lower(), self.palette["surfaces"][surface_key].lower())
                self.assertEqual(tokens["--foreground"].lower(), self.palette["text"]["primary"].lower())
                self.assertEqual(tokens["--primary"].lower(), self.palette["accent"]["primary"].lower())

                # トークン名ホワイトリストと HEX 形式の検証
                for token_name, color in tokens.items():
                    self.assertIn(token_name, ALLOWED_APP_TOKENS, f"未定義トークン: {token_name}")
                    if token_name in TRANSLUCENT_ALLOWED_TOKENS:
                        self.assertTrue(
                            HEX6_RE.match(color) or HEX8_RE.match(color),
                            f"{token_name} の HEX 形式が不正です: {color!r}",
                        )
                    else:
                        self.assertRegex(
                            color,
                            HEX6_RE,
                            f"不透明トークン {token_name} は #RRGGBB である必要があります: {color!r}",
                        )

                # 不透明テキスト/サーフェス対のコントラスト制約（>= 4.5:1）
                opaque_pairs = [
                    ("--background", "--foreground"),
                    ("--editor-surface", "--foreground"),
                    ("--card", "--card-foreground"),
                    ("--popover", "--popover-foreground"),
                    ("--primary", "--primary-foreground"),
                    ("--secondary", "--secondary-foreground"),
                    ("--muted", "--muted-foreground"),
                    ("--background", "--muted-foreground"),
                    ("--accent", "--accent-foreground"),
                    ("--sidebar", "--sidebar-foreground"),
                    ("--sidebar-primary", "--sidebar-primary-foreground"),
                    ("--sidebar-accent", "--sidebar-accent-foreground"),
                    ("--worktree-sidebar", "--worktree-sidebar-foreground"),
                    ("--worktree-sidebar-accent", "--worktree-sidebar-accent-foreground"),
                    ("--host-badge", "--host-badge-foreground"),
                    ("--tab-active", "--tab-active-foreground"),
                    ("--tab-inactive", "--tab-inactive-foreground"),
                    ("--editor-surface", "--text-link"),
                    ("--text-link", "--theme-accent-foreground"),
                    ("--background", "--chat-bold-foreground"),
                    ("--background", "--chat-muted-foreground"),
                    ("--chat-code-block", "--chat-muted-foreground"),
                    ("--chat-code-block", "--foreground"),
                ]
                for bg_key, fg_key in opaque_pairs:
                    ratio = contrast_ratio(
                        parse_hex_rgba(tokens[bg_key])[:3],
                        parse_hex_rgba(tokens[fg_key])[:3],
                    )
                    self.assertGreaterEqual(
                        ratio,
                        4.5,
                        f"{theme_id}: {bg_key}({tokens[bg_key]}) / {fg_key}({tokens[fg_key]}) "
                        f"のコントラスト比 {ratio:.2f}:1 が 4.5:1 未満です",
                    )

                # 半透明サーフェスを背景へ合成した上でのコントラスト制約（>= 4.5:1）
                translucent_checks = [
                    ("--worktree-sidebar-active", "--worktree-sidebar", "--worktree-sidebar-foreground"),
                    ("--editor-selection", "--editor-surface", "--foreground"),
                    ("--chat-user-message", "--background", "--foreground"),
                    ("--chat-user-message", "--background", "--chat-bold-foreground"),
                    ("--chat-inline-code", "--background", "--chat-inline-code-foreground"),
                    ("--chat-inline-code", "--background", "--text-link"),
                    ("--chat-selection", "--background", "--chat-selection-foreground"),
                ]
                for overlay_key, under_key, fg_key in translucent_checks:
                    blended = composite_over(tokens[overlay_key], tokens[under_key])
                    ratio = contrast_ratio(blended, parse_hex_rgba(tokens[fg_key])[:3])
                    self.assertGreaterEqual(
                        ratio,
                        4.5,
                        f"{theme_id}: {overlay_key} over {under_key} vs {fg_key} "
                        f"の合成コントラスト比 {ratio:.2f}:1 が 4.5:1 未満です",
                    )

                # --git-decoration-* は --sidebar 上で >= 3.0:1
                sidebar_rgb = parse_hex_rgba(tokens["--sidebar"])[:3]
                for key, color in tokens.items():
                    if key.startswith("--git-decoration-"):
                        ratio = contrast_ratio(sidebar_rgb, parse_hex_rgba(color)[:3])
                        self.assertGreaterEqual(
                            ratio,
                            3.0,
                            f"{theme_id}: {key}({color}) on --sidebar のコントラスト比 {ratio:.2f}:1 が 3.0:1 未満です",
                        )

                # Monaco tokenColors の構文とコントラスト制約（--editor-surface 上で >= 3.0:1）
                token_colors = data.get("tokenColors", [])
                self.assertTrue(len(token_colors) > 0, "tokenColors が空です")
                editor_bg_rgb = parse_hex_rgba(tokens["--editor-surface"])[:3]

                for idx, rule in enumerate(token_colors):
                    self.assertTrue(set(rule.keys()).issubset({"name", "scope", "settings"}))
                    scope = rule.get("scope")
                    scopes = [scope] if isinstance(scope, str) else scope
                    self.assertIsInstance(scopes, list, f"tokenColors[{idx}].scope が不正です")
                    self.assertTrue(len(scopes) > 0)
                    for s in scopes:
                        self.assertIsInstance(s, str)
                        self.assertTrue(s.strip())
                        self.assertNotIn(" ", s, f"子孫セレクタ（空白含み）は Orca 非対応: {s!r}")

                    settings = rule.get("settings", {})
                    self.assertTrue(set(settings.keys()).issubset({"foreground", "fontStyle"}))
                    if "foreground" in settings:
                        fg = settings["foreground"]
                        self.assertRegex(fg, HEX6_RE, f"tokenColors[{idx}] の HEX が不正です: {fg!r}")
                        ratio = contrast_ratio(editor_bg_rgb, parse_hex_rgba(fg)[:3])
                        self.assertGreaterEqual(
                            ratio,
                            3.0,
                            f"{theme_id}: tokenColors[{idx}] ({fg}) のコントラスト比 {ratio:.2f}:1 が 3.0:1 未満です",
                        )
                    if "fontStyle" in settings:
                        parts = [p for p in settings["fontStyle"].split(" ") if p]
                        self.assertTrue(
                            set(parts).issubset(ALLOWED_FONT_STYLES),
                            f"tokenColors[{idx}] の fontStyle が不正です: {settings['fontStyle']!r}",
                        )

    def test_terminal_themes_schema_and_palette_match(self) -> None:
        """ターミナルテーマのスキーマ・HEX 形式・palette/melty-pink.json との一致を検証する。"""
        expected_keys = {
            "background",
            "foreground",
            "cursor",
            "cursorAccent",
            "selectionBackground",
            "selectionForeground",
            *TERMINAL_ANSI_MAPPING.keys(),
        }

        for entry in self.manifest["contributes"]["terminalThemes"]:
            theme_id = entry["id"]
            surface_key = EXPECTED_VARIANTS[theme_id]
            data = json.loads((ROOT / entry["path"]).read_text(encoding="utf-8"))

            with self.subTest(terminal_theme=theme_id):
                self.assertEqual(set(data.keys()), {"schemaVersion", "mode", "terminal"})
                self.assertEqual(data["schemaVersion"], 1)
                self.assertEqual(data["mode"], "light")

                terminal: dict[str, str] = data["terminal"]
                self.assertEqual(set(terminal.keys()), expected_keys)
                for key, color in terminal.items():
                    self.assertRegex(color, HEX6_RE, f"{theme_id}: {key} の HEX が不正です: {color!r}")

                # 基本カラーの一致検証
                self.assertEqual(terminal["background"].lower(), self.palette["surfaces"][surface_key].lower())
                self.assertEqual(terminal["foreground"].lower(), self.palette["text"]["primary"].lower())
                self.assertEqual(terminal["cursor"].lower(), self.palette["accent"]["primary"].lower())
                self.assertEqual(terminal["cursorAccent"].lower(), self.palette["surfaces"]["pure"].lower())
                self.assertEqual(terminal["selectionBackground"].lower(), self.palette["surfaces"]["frame"].lower())
                self.assertEqual(terminal["selectionForeground"].lower(), self.palette["text"]["primary"].lower())

                # 16色 ANSI パレットの一致検証
                for term_key, palette_ansi_key in TERMINAL_ANSI_MAPPING.items():
                    self.assertEqual(
                        terminal[term_key].lower(),
                        self.palette["ansi"][palette_ansi_key].lower(),
                        f"{theme_id}: ANSI {term_key} が palette/melty-pink.json と一致しません",
                    )


if __name__ == "__main__":
    unittest.main()
