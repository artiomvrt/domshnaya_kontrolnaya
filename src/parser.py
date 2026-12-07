"""Разбор учебного конфигурационного языка с помощью Lark."""

from lark import Lark, Transformer, UnexpectedInput
from lark.exceptions import VisitError

GRAMMAR = r"""
start: statement+
statement: "set" NAME "=" value
?value: NUMBER                 -> number
      | "@{" [pair (";" pair)* ";"?] "}" -> mapping
      | "$" NAME "$"           -> reference
pair: NAME "=" value

NAME: /[a-z]+/
NUMBER: /\d+/
COMMENT: /\*>[^\r\n]*/
%ignore COMMENT
%import common.WS
%ignore WS
"""

PARSER = Lark(GRAMMAR, parser="lalr")


class ConfigBuilder(Transformer):
    """Преобразует дерево разбора в словари и числа."""

    def __init__(self):
        super().__init__()
        self.constants = {}

    def start(self, items):
        """Собирает все объявления верхнего уровня."""
        return dict(items)

    def statement(self, items):
        """Сохраняет объявленную константу."""
        name = str(items[0])
        if name in self.constants:
            raise ValueError(f"Константа '{name}' объявлена повторно")
        value = items[1]
        self.constants[name] = value
        return name, value

    def number(self, items):
        """Преобразует число в целое значение."""
        return int(items[0])

    def reference(self, items):
        """Подставляет значение ранее объявленной константы."""
        name = str(items[0])
        if name not in self.constants:
            raise ValueError(f"Константа '{name}' ещё не объявлена")
        return self.constants[name]

    def pair(self, items):
        """Возвращает пару ключ-значение из словаря."""
        return str(items[0]), items[1]

    def mapping(self, items):
        """Собирает словарь и проверяет повторные ключи."""
        result = {}
        for pair in items:
            if pair is None:
                continue
            name, value = pair
            if name in result:
                raise ValueError(f"Ключ '{name}' указан повторно")
            result[name] = value
        return result


def parse_config(text):
    """Разбирает исходный текст и возвращает конфигурацию."""
    try:
        tree = PARSER.parse(text)
        return ConfigBuilder().transform(tree)
    except UnexpectedInput as error:
        message = (
            f"Синтаксическая ошибка: строка {error.line}, "
            f"столбец {error.column}"
        )
        raise ValueError(message) from error
    except VisitError as error:
        if isinstance(error.orig_exc, ValueError):
            raise error.orig_exc
        raise
