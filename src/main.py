"""Запуск переводчика из командной строки."""

import argparse
import sys
from pathlib import Path

from .parser import parse_config
from .yaml_writer import to_yaml


def build_parser():
    """Создаёт параметры командной строки."""
    parser = argparse.ArgumentParser(
        description="Переводчик учебного языка в YAML"
    )
    parser.add_argument(
        "-o", "--output", required=True, help="Путь к YAML-файлу"
    )
    return parser


def main(argv=None):
    """Читает программу из stdin и записывает YAML в файл."""
    args = build_parser().parse_args(argv)
    try:
        config = parse_config(sys.stdin.read())
        output = Path(args.output)
        output.parent.mkdir(parents=True, exist_ok=True)
        output.write_text(to_yaml(config), encoding="utf-8")
    except (OSError, ValueError) as error:
        print(f"Ошибка: {error}", file=sys.stderr)
        return 1
    print(f"YAML сохранён: {output}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
