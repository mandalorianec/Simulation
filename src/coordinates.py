from __future__ import annotations


class Coordinates:
    """
    Представляет двумерную точку с высотой (height) и шириной (width).
    """

    def __init__(self, height: int, width: int):
        """
        Инициализирует объект Coordinates.

        :param height: вертикальная координата.
        :param width: горизонтальная координата.
        """
        self.height = height
        self.width = width

    def __eq__(self, other: object) -> bool:
        """Сравнивает две точки по высоте и ширине."""
        if not isinstance(other, Coordinates):
            return NotImplemented
        return (self.height, self.width) == (other.height, other.width)

    def __hash__(self) -> int:
        """Возвращает хеш-код для использования в dict/set."""
        return hash((self.height, self.width))

    def __repr__(self) -> str:
        """Строковое представление точки: "Coordinates: (height, width)"."""
        return f"{self.__class__.__name__}: ({self.height}, {self.width})"
