import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "scripts"))
import check_profiles as cp  # noqa: E402

CZ = """## 3. Nástroje
### 3.3 Web
- Doména. [P4]
- Web. [P4]
### 4.7 Profily
Značka `[P1]` je příklad.
<!-- profily:začátek -->
- 3.3: P4 ×2
- 8: P3 ×1
<!-- profily:konec -->
## 8. Bezpečnost
- Tokeny. [P3]
```
[P1] v bloku kódu se počítá, nadpis se nečte
## 99. not a heading
```
"""
EN = (CZ.replace("profily:začátek", "profiles:start").replace("profily:konec", "profiles:end"))


class CheckProfiles(unittest.TestCase):
    def test_match(self):
        cz = CZ.replace("```\n[P1] v bloku kódu se počítá, nadpis se nečte\n## 99. not a heading\n```\n", "")
        en = EN.replace("```\n[P1] v bloku kódu se počítá, nadpis se nečte\n## 99. not a heading\n```\n", "")
        self.assertEqual(cp.check(cz, en), [])

    def test_code_block_heading_ignored(self):
        cz = CZ.replace("- 8: P3 ×1", "- 8: P1 ×1\n- 8: P3 ×1")
        en = EN.replace("- 8: P3 ×1", "- 8: P1 ×1\n- 8: P3 ×1")
        self.assertEqual(cp.check(cz, en), [])

    def test_missing_tag_fails(self):
        cz = CZ.replace("- Web. [P4]", "- Web.")
        self.assertTrue(cp.check(cz, EN))

    def test_extra_tag_fails(self):
        en = EN.replace("- Tokeny. [P3]", "- Tokeny. [P3] [P3]")
        self.assertTrue(cp.check(CZ, en))

    def test_list_mismatch_fails(self):
        cz = CZ.replace("- 3.3: P4 ×2", "- 3.3: P4 ×3")
        self.assertTrue(cp.check(cz, EN))

    def test_missing_markers_fail(self):
        self.assertTrue(cp.check(CZ.replace("<!-- profily:konec -->", ""), EN))

    def test_unreadable_list_fails(self):
        cz = CZ.replace("- 3.3: P4 ×2", "- 3.3 P4 2")
        self.assertTrue(cp.check(cz, EN))


    def test_render_roundtrip(self):
        counts = cp.count_tags(CZ)
        self.assertEqual(cp.parse(cp.render(counts)), counts)
        self.assertLess(cp.render(counts).index("- 3.3"), cp.render(counts).index("- 8"))


if __name__ == "__main__":
    unittest.main()
