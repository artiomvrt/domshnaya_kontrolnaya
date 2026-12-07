"""Проверки записи результата в YAML."""

import unittest

from src.yaml_writer import to_yaml


class YamlWriterTests(unittest.TestCase):
    """Проверяет простые и вложенные YAML-значения."""

    def test_nested_values(self):
        data = {"app": {"port": 8080, "empty": {}}}
        expected = "app:\n  port: 8080\n  empty: {}\n"
        self.assertEqual(to_yaml(data), expected)


if __name__ == "__main__":
    unittest.main()
