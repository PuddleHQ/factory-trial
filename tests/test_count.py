import unittest

from wordkit import count_words


class CountWords(unittest.TestCase):
    def test_words_are_split_at_any_whitespace(self):
        self.assertEqual(count_words("one two\tthree\nfour"), 4)

    def test_an_empty_text_has_no_words(self):
        self.assertEqual(count_words("  "), 0)


if __name__ == "__main__":
    unittest.main()
