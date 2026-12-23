import unittest

from wordkit import title_case


class TitleCase(unittest.TestCase):
    def test_each_word_is_capitalised(self):
        self.assertEqual(title_case("hello world"), "Hello World")


if __name__ == "__main__":
    unittest.main()
