import unittest

from wordkit import count_sentences, count_words


class CountWords(unittest.TestCase):
    def test_words_are_split_at_any_whitespace(self):
        self.assertEqual(count_words("one two\tthree\nfour"), 4)

    def test_an_empty_text_has_no_words(self):
        self.assertEqual(count_words("  "), 0)


class CountSentences(unittest.TestCase):
    def test_two_plain_sentences(self):
        self.assertEqual(count_sentences("It rains. We stay."), 2)

    def test_a_run_of_end_marks_is_one_end(self):
        self.assertEqual(count_sentences("Really?!"), 1)

    def test_a_point_inside_a_number_is_no_end(self):
        self.assertEqual(count_sentences("Pi is about 3.14 here."), 1)

    def test_text_with_no_end_mark_is_one_sentence(self):
        self.assertEqual(count_sentences("no end mark"), 1)

    def test_an_empty_text_has_no_sentences(self):
        self.assertEqual(count_sentences(""), 0)
        self.assertEqual(count_sentences(" \n\t"), 0)


if __name__ == "__main__":
    unittest.main()
