import unittest
from word_utils import most_common_word


class TestMostCommonWord(unittest.TestCase):

    def test_normal_text(self):
        text = "кот собака кот мышь кот"
        result = most_common_word(text)
        self.assertEqual(result, ("кот", 3))

    def test_empty_text(self):
        text = ""
        result = most_common_word(text)
        self.assertEqual(result, (None, 0))

    def test_case_insensitive(self):
        text = "Cat cat CAT dog"
        result = most_common_word(text)
        self.assertEqual(result, ("cat", 3))

    def test_punctuation(self):
        text = "привет! привет, привет."
        result = most_common_word(text)
        self.assertEqual(result, ("привет", 3))


if __name__ == "__main__":
    unittest.main()