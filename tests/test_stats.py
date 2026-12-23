import unittest

from wordkit import average_sentence_length


class AverageSentenceLength(unittest.TestCase):
    def test_words_are_divided_by_sentences(self):
        self.assertEqual(average_sentence_length("It rains a lot. We stay."), 3.0)

    def test_the_average_is_not_rounded(self):
        self.assertEqual(average_sentence_length("It rains. We stay in."), 2.5)

    def test_text_with_no_end_mark_is_one_sentence(self):
        self.assertEqual(average_sentence_length("no end mark"), 3.0)

    def test_a_text_without_sentences_gives_zero(self):
        for text in ("", " \n\t"):
            result = average_sentence_length(text)
            self.assertIsInstance(result, float)
            self.assertEqual(result, 0.0)


if __name__ == "__main__":
    unittest.main()
