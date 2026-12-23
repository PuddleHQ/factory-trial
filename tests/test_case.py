import unittest

from wordkit import title_case


class TitleCase(unittest.TestCase):
    def test_each_word_is_capitalised(self):
        self.assertEqual(title_case("hello world"), "Hello World")

    def test_letters_after_an_apostrophe_are_not_capitalised(self):
        self.assertEqual(title_case("don't"), "Don't")


if __name__ == "__main__":
    unittest.main()
