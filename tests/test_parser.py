"""Проверки разбора всех конструкций варианта 3."""

import unittest

from src.parser import parse_config


class ParserTests(unittest.TestCase):
    """Проверяет грамматику, вложенность и константы."""

    def test_integer(self):
        self.assertEqual(parse_config("set port = 8080"), {"port": 8080})

    def test_nested_dictionaries(self):
        text = "set app = @{server = @{port = 80;};}"
        self.assertEqual(
            parse_config(text),
            {"app": {"server": {"port": 80}}},
        )

    def test_comments_and_empty_dictionary(self):
        text = "*> comment\nset empty = @{}\nset count = 2 *> end"
        self.assertEqual(
            parse_config(text), {"empty": {}, "count": 2}
        )

    def test_constant_substitution(self):
        text = "set base = 4 set app = @{workers = $base$;}"
        self.assertEqual(
            parse_config(text),
            {"base": 4, "app": {"workers": 4}},
        )

    def test_dictionary_constant_substitution(self):
        text = "set server = @{port = 80;} set app = $server$"
        self.assertEqual(
            parse_config(text),
            {"server": {"port": 80}, "app": {"port": 80}},
        )

    def test_unknown_constant(self):
        with self.assertRaisesRegex(ValueError, "ещё не объявлена"):
            parse_config("set app = $missing$")

    def test_duplicate_constant(self):
        with self.assertRaisesRegex(ValueError, "повторно"):
            parse_config("set port = 80 set port = 81")

    def test_duplicate_dictionary_key(self):
        text = "set app = @{port = 80; port = 81;}"
        with self.assertRaisesRegex(ValueError, "повторно"):
            parse_config(text)

    def test_syntax_error(self):
        with self.assertRaisesRegex(ValueError, "строка"):
            parse_config("set app @{port = 80;}")


if __name__ == "__main__":
    unittest.main()
