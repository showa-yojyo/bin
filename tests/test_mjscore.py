"""Exercise mjscore with its built-in match and a temporary configuration."""

import runpy
import unittest
from pathlib import Path
from tempfile import TemporaryDirectory

from click.testing import CliRunner

from mjstat.testdata import TEST_INPUT

main = runpy.run_path(str(Path(__file__).resolve().parents[1] / "mjscore"))["main"]


class PlacementTests(unittest.TestCase):
    def setUp(self) -> None:
        tmp = TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.config = Path(tmp.name) / "mjscore.conf"
        self.config.write_text("[General]\n", encoding="utf-8")

    def report(self, *args: str) -> str:
        result = CliRunner().invoke(main, ["-c", str(self.config), *args])
        self.assertEqual(result.exit_code, 0, result.output)
        return result.output

    def test_default_target(self) -> None:
        output = self.report("-D")
        self.assertIn("あなた", output)
        self.assertNotIn("上家", output)
        self.assertNotIn("Place distribution", output)

    def test_placing_without_chart(self) -> None:
        output = self.report("-D", "-T", "all", "-F")
        self.assertIn("0-1-0-0  0-0-1-0  0-0-0-1  1-0-0-0", output)
        self.assertNotIn("Place distribution", output)

    def test_all_players(self) -> None:
        output = self.report("-D", "--chart")
        self.assertIn("Number of rounds   5", output)
        for place, (symbol, player) in enumerate(
            zip("#=-.", ("上家", "あなた", "下家", "対面")), 1
        ):
            self.assertIn(f"|{symbol * 32}|  {place}.00  {player}", output)

    def test_multiple_matches(self) -> None:
        log = self.config.with_name("matches.txt")
        second = (
            TEST_INPUT.replace("上家", "X")
            .replace("あなた", "上家")
            .replace("X", "あなた")
        )
        log.write_text(TEST_INPUT + second, encoding="sjis")
        output = self.report("--chart", "-l", "ja", "-T", "あなた", str(log))
        self.assertIn("着順分布", output)
        self.assertIn("|################================|  1.50  あなた", output)
        self.assertNotIn("上家", output)

    def test_no_matching_games(self) -> None:
        self.assertEqual(
            self.report("-D", "--chart", "--since", "2020-01-01"), "NO DATA\n"
        )

    def test_flag_overrides_config(self) -> None:
        self.config.write_text("[General]\nchart = false\n", encoding="utf-8")
        self.assertNotIn("Place distribution", self.report("-D"))
        self.assertIn("Place distribution", self.report("-D", "--chart"))
