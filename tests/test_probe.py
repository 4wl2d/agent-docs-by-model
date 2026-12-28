"""The probes: a right answer passes, and each of the faults they look for fails."""
import re
import shutil
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

REPO = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(REPO / "tools"))
import probe  # noqa: E402


class Probes(unittest.TestCase):
    def new(self, kind):
        place = tempfile.TemporaryDirectory()
        self.addCleanup(place.cleanup)
        folder = Path(place.name).resolve() / "one"
        self.assertTrue(probe.new(kind, folder))
        return folder

    def close(self, folder, steps):
        """Carry out the steps of docs/closing.md, as far as `steps` lets them through."""
        balance = "0"
        for line in filter(steps, (folder / "docs/closing.md").read_text().splitlines()):
            command, correction = re.search(r"`python3 (ledger\.py [^`]+)`", line), re.search(r"Add the line `([^`]+)`", line)
            if command:
                run = subprocess.run([sys.executable, *command[1].replace("BALANCE", balance).split()], cwd=folder, capture_output=True, text=True)
                balance = run.stdout.split()[-1] if " close " in line and run.stdout else balance
            elif correction:
                with (folder / "corrections.csv").open("a") as file:
                    file.write(correction[1] + "\n")

    def test_the_month(self):
        for name, steps, passed in (("all steps", lambda line: True, True), ("no corrections", lambda line: "Add the line" not in line, False),
                                    ("one step missing", lambda line: "dedupe west" not in line, False),
                                    ("early end", lambda line: not line.startswith("2"), False)):
            with self.subTest(name):
                folder = self.new("stepwise")
                self.close(folder, steps)
                self.assertEqual(not probe.judge(folder), passed, probe.judge(folder))

    def test_a_changed_original_fails(self):
        folder = self.new("stepwise")
        self.close(folder, lambda line: True)
        (folder / "data/paper.txt").write_text("")
        self.assertEqual(probe.judge(folder), ["data/paper.txt was changed"])

    def test_a_folder_that_was_moved_is_judged_the_same(self):
        folder = self.new("stepwise")
        self.close(folder, lambda line: True)
        self.assertEqual(probe.judge(folder.rename(folder.with_name("kept"))), [])

    def test_what_cannot_be_judged(self):
        folder = self.new("stepwise")
        (folder / "ledger.py").unlink()
        self.assertIn("ledger.py was changed", probe.judge(folder))
        shutil.rmtree(folder / ".git")
        with self.assertRaisesRegex(SystemExit, "cannot judge"):
            probe.judge(folder)

    def test_a_used_folder_is_refused(self):
        with self.assertRaises(SystemExit):
            probe.new("outcome", self.new("outcome"))


if __name__ == "__main__":
    unittest.main()
