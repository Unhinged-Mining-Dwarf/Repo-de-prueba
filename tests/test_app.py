import unittest

from buscaminas import __version__


class AppSmokeTest(unittest.TestCase):
    def test_version_exists(self) -> None:
        self.assertEqual(__version__, "0.1.0")


if __name__ == "__main__":
    unittest.main()
