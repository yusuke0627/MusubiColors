"""Chatwork Chrome 拡張機能（Melty Pink）の検証テスト。"""

import json
import pathlib
import re
import struct
import unittest

ROOT = pathlib.Path(__file__).resolve().parent.parent
CHATWORK_DIR = ROOT / "chatwork"
PALETTE_PATH = ROOT / "palette" / "melty-pink.json"


class ChatworkExtensionTest(unittest.TestCase):
    def setUp(self) -> None:
        self.manifest = json.loads(
            (CHATWORK_DIR / "manifest.json").read_text(encoding="utf-8")
        )
        self.palette = json.loads(PALETTE_PATH.read_text(encoding="utf-8"))

    def test_manifest_v3_structure(self) -> None:
        self.assertEqual(self.manifest["manifest_version"], 3)
        self.assertIn("storage", self.manifest["permissions"])
        scripts = self.manifest["content_scripts"]
        self.assertEqual(len(scripts), 1)
        self.assertEqual(
            set(scripts[0]["matches"]),
            {"https://www.chatwork.com/*", "https://kcw.kddi.ne.jp/*"},
        )
        self.assertEqual(scripts[0]["run_at"], "document_start")

    def test_all_referenced_assets_exist(self) -> None:
        cs = self.manifest["content_scripts"][0]
        refs = [
            self.manifest["action"]["default_popup"],
            *self.manifest["action"]["default_icon"].values(),
            *self.manifest["icons"].values(),
            *cs["css"],
            *cs["js"],
        ]
        for rel in refs:
            self.assertTrue((CHATWORK_DIR / rel).is_file(), f"Missing: {rel}")

    def test_png_icons_dimensions(self) -> None:
        for size_str, rel in self.manifest["icons"].items():
            data = (CHATWORK_DIR / rel).read_bytes()
            self.assertEqual(data[:8], b"\x89PNG\r\n\x1a\n")
            w, h = struct.unpack(">II", data[16:24])
            expected = int(size_str)
            self.assertEqual((w, h), (expected, expected), f"Icon size mismatch: {rel}")

    def test_css_braces_and_light_mode_scope(self) -> None:
        # すべての Chatwork 向けテーマ CSS は html.light[data-musubi-theme...] でスコープし、
        # 公式ダークモード時や OFF 時に漏れないことを検証する
        for css_name in [
            "themes/tokens-melty-pink.css",
            "themes/tokens-melty-pink-milk.css",
            "themes/chatwork-melty-pink.css",
        ]:
            text = (CHATWORK_DIR / css_name).read_text(encoding="utf-8")
            self.assertEqual(
                text.count("{"), text.count("}"), f"Unbalanced braces in {css_name}"
            )
            no_comments = re.sub(r"/\*.*?\*/", "", text, flags=re.S)
            selectors = re.findall(r"([^{}]+)\{", no_comments)
            self.assertTrue(selectors, f"No selectors found in {css_name}")
            for sel_block in selectors:
                for sel in sel_block.split(","):
                    s = sel.strip()
                    if not s:
                        continue
                    self.assertTrue(
                        s.startswith("html.light[data-musubi-theme"),
                        f"Unscoped selector in {css_name}: {s}",
                    )

    def test_palette_alignment(self) -> None:
        surfaces = self.palette["palette"]["surfaces"]
        text_colors = self.palette["palette"]["text"]
        accent = self.palette["palette"]["accent"]

        pink_css = (CHATWORK_DIR / "themes" / "tokens-melty-pink.css").read_text(
            encoding="utf-8"
        ).lower()
        milk_css = (CHATWORK_DIR / "themes" / "tokens-melty-pink-milk.css").read_text(
            encoding="utf-8"
        ).lower()

        self.assertIn(f"--mp-canvas: {surfaces['canvas'].lower()};", pink_css)
        self.assertIn(f"--mp-canvas: {surfaces['milk'].lower()};", milk_css)
        for css in (pink_css, milk_css):
            self.assertIn(f"--mp-text-primary: {text_colors['primary'].lower()};", css)
            self.assertIn(f"--mp-accent: {accent['primary'].lower()};", css)
            self.assertIn(f"--mp-accent-rose: {accent['rose'].lower()};", css)


if __name__ == "__main__":
    unittest.main()
