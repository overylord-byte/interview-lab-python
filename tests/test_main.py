import unittest
from contextlib import redirect_stdout
from io import StringIO

from main import main


class MainTest(unittest.TestCase):
    def test_main_reports_readiness(self) -> None:
        output = StringIO()
        with redirect_stdout(output):
            main()
        self.assertEqual(output.getvalue(), "Python sandbox ready\n")
