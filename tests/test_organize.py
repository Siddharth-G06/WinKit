import tempfile
import unittest
from pathlib import Path

import kit
import tools


class OrganizeTest(unittest.TestCase):
    def test_apply_then_undo(self):
        with tempfile.TemporaryDirectory() as tmp:
            tools.DATA_DIR = Path(tmp) / "data"
            box = Path(tmp) / "box"
            box.mkdir()
            (box / "a.pdf").write_text("x")
            kit.main(["organize", str(box), "--apply"])
            self.assertTrue((box / "Documents" / "a.pdf").exists())
            kit.main(["organize", "--undo"])
            self.assertTrue((box / "a.pdf").exists())


if __name__ == "__main__":
    unittest.main()
