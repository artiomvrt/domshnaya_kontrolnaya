"""Запись разобранной конфигурации в простой YAML."""

def to_yaml(config):
    """Преобразует словари и числа в текст YAML."""
    lines = []
    _add_entries(config, 0, lines)
    return "\n".join(lines) + "\n"

def _add_entries(values, level, lines):
    """Добавляет элементы словаря с нужными отступами."""
    for key, value in values.items():
        prefix = " " * level + f"{key}:"
        if isinstance(value, dict):
            if value:
                lines.append(prefix)
                _add_entries(value, level + 2, lines)
            else:
                lines.append(prefix + " {}")
        else:
            lines.append(prefix + f" {value}")
