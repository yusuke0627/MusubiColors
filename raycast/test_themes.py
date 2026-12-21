"""Raycast カスタムテーマ JSON および raycast://theme インポート URL の整合性を検証するテスト。"""

from __future__ import annotations

import json
import re
import unittest
from pathlib import Path
from urllib.parse import parse_qs, quote, urlsplit

ROOT = Path(__file__).resolve().parent.parent
PALETTE_PATH = ROOT / "palette" / "melty-pink.json"
THEMES_DIR = Path(__file__).resolve().parent / "themes"

HEX_COLOR_RE = re.compile(r"^#[0-9A-F]{6}$")

# raycast/ray-so の makeRaycastImportUrl が要求する colors の固定順序
ORDERED_COLOR_KEYS = (
    "background",
    "backgroundSecondary",
    "text",
    "selection",
    "loader",
    "red",
    "orange",
    "yellow",
    "green",
    "blue",
    "purple",
    "magenta",
)

EXPECTED_TOP_LEVEL_KEYS = {
    "author",
    "authorUsername",
    "version",
    "name",
    "appearance",
    "colors",
}

EXPECTED_VARIANTS = {
    "melty-pink": {
        "name": "Melty Pink",
        "background_key": "canvas",
        "background_secondary_key": "toolbar",
    },
    "melty-pink-milk": {
        "name": "Melty Pink Milk",
        "background_key": "milk",
        "background_secondary_key": "canvas",
    },
}


def parse_hex_rgb(color: str) -> tuple[float, float, float]:
    """#RRGGBB を (r, g, b)（各 0.0〜1.0）へ変換する。"""
    raw = color.lstrip("#")
    return (
        int(raw[0:2], 16) / 255.0,
        int(raw[2:4], 16) / 255.0,
        int(raw[4:6], 16) / 255.0,
    )


def composite_over(fg_hex: str, bg_hex: str, alpha: float) -> tuple[float, float, float]:
    """前景色を alpha 不透明度で背景色へ合成した RGB を返す。"""
    fr, fg, fb = parse_hex_rgb(fg_hex)
    br, bg, bb = parse_hex_rgb(bg_hex)
    return (
        fr * alpha + br * (1.0 - alpha),
        fg * alpha + bg * (1.0 - alpha),
        fb * alpha + bb * (1.0 - alpha),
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


def build_raycast_import_url(theme: dict) -> str:
    """raycast/ray-so の makeRaycastImportUrl と同等のディープリンク URL を生成する。"""
    params = [
        f"{quote(key, safe='')}={quote(str(value), safe='')}"
        for key, value in theme.items()
        if key != "colors"
    ]
    ordered_colors = [quote(theme["colors"][key], safe="") for key in ORDERED_COLOR_KEYS]
    params.append(f"colors={','.join(ordered_colors)}")
    return f"raycast://theme?{'&'.join(params)}"


class RaycastThemeTest(unittest.TestCase):
    """Melty Pink / Melty Pink Milk の Raycast テーマ検証テスト。"""

    @classmethod
    def setUpClass(cls) -> None:
        cls.source = json.loads(PALETTE_PATH.read_text(encoding="utf-8"))["palette"]

    def test_theme_json_schema_palette_and_contrast(self) -> None:
        """テーマ JSON のスキーマ・パレット整合性・コントラスト比を検証する。"""
        expected_support_colors = {
            "red": self.source["semantic"]["red"],
            "orange": self.source["semantic"]["peach"],
            "yellow": self.source["semantic"]["yellow"],
            "green": self.source["semantic"]["green"],
            "blue": self.source["semantic"]["blue"],
            "purple": self.source["semantic"]["mauve"],
            "magenta": self.source["accent"]["rose"],
        }

        for slug, spec in EXPECTED_VARIANTS.items():
            theme_path = THEMES_DIR / f"{slug}.json"
            with self.subTest(variant=slug):
                self.assertTrue(theme_path.is_file(), f"テーマファイルが見つかりません: {theme_path}")
                data = json.loads(theme_path.read_text(encoding="utf-8"))

                # トップレベルキーとメタデータ検証
                self.assertEqual(set(data.keys()), EXPECTED_TOP_LEVEL_KEYS)
                self.assertEqual(data["author"], "MusubiColors")
                self.assertEqual(data["authorUsername"], "yusuke0627")
                self.assertEqual(data["version"], "1")
                self.assertEqual(data["name"], spec["name"])
                self.assertEqual(data["appearance"], "light")

                # colors キーと HEX 形式検証
                colors: dict[str, str] = data["colors"]
                self.assertEqual(tuple(colors.keys()), ORDERED_COLOR_KEYS)
                for key, color in colors.items():
                    self.assertRegex(
                        color,
                        HEX_COLOR_RE,
                        f"{slug}: colors.{key} は大文字 #RRGGBB である必要があります: {color!r}",
                    )

                # palette/melty-pink.json との厳密な一致確認
                self.assertEqual(
                    colors["background"].lower(),
                    self.source["surfaces"][spec["background_key"]].lower(),
                )
                self.assertEqual(
                    colors["backgroundSecondary"].lower(),
                    self.source["surfaces"][spec["background_secondary_key"]].lower(),
                )
                self.assertEqual(colors["text"].lower(), self.source["text"]["primary"].lower())
                self.assertEqual(colors["selection"].lower(), self.source["accent"]["primary"].lower())
                self.assertEqual(colors["loader"].lower(), self.source["accent"]["rose"].lower())

                for color_key, expected_hex in expected_support_colors.items():
                    self.assertEqual(
                        colors[color_key].lower(),
                        expected_hex.lower(),
                        f"{slug}: colors.{color_key} が palette/melty-pink.json と一致しません",
                    )

                # コントラスト検証（背景および 10% selection 合成背景上で text が 4.5:1 以上）
                text_rgb = parse_hex_rgb(colors["text"])
                for bg_key in ("background", "backgroundSecondary"):
                    bg_rgb = parse_hex_rgb(colors[bg_key])
                    ratio = contrast_ratio(bg_rgb, text_rgb)
                    self.assertGreaterEqual(
                        ratio,
                        4.5,
                        f"{slug}: {bg_key} vs text のコントラスト比 {ratio:.2f}:1 が 4.5:1 未満です",
                    )

                    selected_bg = composite_over(colors["selection"], colors[bg_key], alpha=0.10)
                    selected_ratio = contrast_ratio(selected_bg, text_rgb)
                    self.assertGreaterEqual(
                        selected_ratio,
                        4.5,
                        f"{slug}: selection(10%) over {bg_key} vs text のコントラスト比 "
                        f"{selected_ratio:.2f}:1 が 4.5:1 未満です",
                    )

    def test_raycast_import_urls_match_json(self) -> None:
        """raycast://theme インポート URL が対応する JSON と完全に一致すること。"""
        for slug in EXPECTED_VARIANTS:
            json_path = THEMES_DIR / f"{slug}.json"
            url_path = THEMES_DIR / f"{slug}.raycast-url"
            with self.subTest(variant=slug):
                self.assertTrue(url_path.is_file(), f"URL ファイルが見つかりません: {url_path}")
                lines = url_path.read_text(encoding="utf-8").splitlines()
                self.assertEqual(len(lines), 1, f"{url_path.name} は 1 行である必要があります")

                url_str = lines[0].strip()
                theme = json.loads(json_path.read_text(encoding="utf-8"))
                expected_url = build_raycast_import_url(theme)
                self.assertEqual(url_str, expected_url)

                # パースして各パラメータ・12色順序が復元できることも確認
                parsed = urlsplit(url_str)
                self.assertEqual(parsed.scheme, "raycast")
                self.assertEqual(parsed.netloc, "theme")

                query = parse_qs(parsed.query, strict_parsing=True)
                self.assertEqual(query["author"], [theme["author"]])
                self.assertEqual(query["authorUsername"], [theme["authorUsername"]])
                self.assertEqual(query["version"], [theme["version"]])
                self.assertEqual(query["name"], [theme["name"]])
                self.assertEqual(query["appearance"], [theme["appearance"]])

                color_list = query["colors"][0].split(",")
                self.assertEqual(len(color_list), len(ORDERED_COLOR_KEYS))
                for idx, key in enumerate(ORDERED_COLOR_KEYS):
                    self.assertEqual(color_list[idx], theme["colors"][key])


if __name__ == "__main__":
    unittest.main()
