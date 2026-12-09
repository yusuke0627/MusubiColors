"""Ghostty / Superlogical Rex テーマファイルの構文とパレット整合性を検証するテスト。"""

from __future__ import annotations

import json
import re
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
PALETTE_PATH = ROOT / "palette" / "melty-pink.json"
THEMES_DIR = Path(__file__).resolve().parent / "themes"

HEX_COLOR_RE = re.compile(r"^#[0-9a-fA-F]{6}$")
PALETTE_ENTRY_RE = re.compile(r"^(\d+)=(#[0-9a-fA-F]{6})$")

ANSI_KEYS = [
    "black",
    "red",
    "green",
    "yellow",
    "blue",
    "magenta",
    "cyan",
    "white",
    "bright_black",
    "bright_red",
    "bright_green",
    "bright_yellow",
    "bright_blue",
    "bright_magenta",
    "bright_cyan",
    "bright_white",
]

REQUIRED_KEYS = {
    "background",
    "foreground",
    "cursor-color",
    "cursor-text",
    "selection-background",
    "selection-foreground",
}


def parse_ghostty_theme(path: Path) -> tuple[dict[str, str], dict[int, str]]:
    """Ghostty テーマファイルをパースし、通常キーと palette(0-15) を返す。"""
    settings: dict[str, str] = {}
    palette: dict[int, str] = {}

    for lineno, raw_line in enumerate(path.read_text(encoding="utf-8").splitlines(), start=1):
        line = raw_line.strip()
        if not line or line.startswith("#"):
            continue
        if "=" not in line:
            raise AssertionError(f"{path.name}:{lineno}: '=' が含まれていません: {raw_line!r}")

        key, value = (part.strip() for part in line.split("=", 1))
        if key == "palette":
            match = PALETTE_ENTRY_RE.match(value)
            if not match:
                raise AssertionError(
                    f"{path.name}:{lineno}: palette の書式が不正です: {value!r}"
                )
            index = int(match.group(1))
            color = match.group(2).lower()
            if index in palette:
                raise AssertionError(f"{path.name}:{lineno}: palette index {index} が重複しています")
            palette[index] = color
        else:
            if key not in REQUIRED_KEYS:
                raise AssertionError(f"{path.name}:{lineno}: 想定外のキーです: {key!r}")
            if key in settings:
                raise AssertionError(f"{path.name}:{lineno}: キー {key!r} が重複しています")
            if not HEX_COLOR_RE.match(value):
                raise AssertionError(
                    f"{path.name}:{lineno}: {key} の HEX 値が不正です: {value!r}"
                )
            settings[key] = value.lower()

    return settings, palette


class GhosttyThemeTest(unittest.TestCase):
    """Melty Pink / Melty Pink Milk の Ghostty テーマ検証テスト。"""

    @classmethod
    def setUpClass(cls) -> None:
        cls.source = json.loads(PALETTE_PATH.read_text(encoding="utf-8"))["palette"]

    def _assert_theme_matches_palette(self, filename: str, expected_bg: str) -> None:
        theme_path = THEMES_DIR / filename
        self.assertTrue(theme_path.is_file(), f"テーマファイルが見つかりません: {theme_path}")

        settings, palette = parse_ghostty_theme(theme_path)

        # 必須キーがすべて揃っていること
        self.assertEqual(set(settings.keys()), REQUIRED_KEYS)

        # 基本カラーが palette/melty-pink.json と一致すること
        self.assertEqual(settings["background"], expected_bg.lower())
        self.assertEqual(settings["foreground"], self.source["text"]["primary"].lower())
        self.assertEqual(settings["cursor-color"], self.source["accent"]["primary"].lower())
        self.assertEqual(settings["cursor-text"], self.source["surfaces"]["pure"].lower())
        self.assertEqual(settings["selection-background"], self.source["surfaces"]["frame"].lower())
        self.assertEqual(settings["selection-foreground"], self.source["text"]["primary"].lower())

        # ANSI 0〜15 が過不足なく一致すること
        self.assertEqual(set(palette.keys()), set(range(16)))
        for idx, ansi_name in enumerate(ANSI_KEYS):
            self.assertEqual(
                palette[idx],
                self.source["ansi"][ansi_name].lower(),
                f"{filename}: palette[{idx}] ({ansi_name}) が一致しません",
            )

    def test_melty_pink(self) -> None:
        self._assert_theme_matches_palette("melty-pink", self.source["surfaces"]["canvas"])

    def test_melty_pink_milk(self) -> None:
        self._assert_theme_matches_palette("melty-pink-milk", self.source["surfaces"]["milk"])


if __name__ == "__main__":
    unittest.main()
