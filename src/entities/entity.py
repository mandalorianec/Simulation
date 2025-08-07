from src.coordinates import Coordinates


class Entity:
    """
    Базовый класс для всех существ в симуляции.
    Хранит координаты и позволяет их получать/устанавливать.
    """

    def __init__(self, coord: Coordinates):
        """
        Инициализирует Entity.

        :param coord: начальные координаты.
        """
        self._coordinates = coord

    @property
    def coordinates(self) -> Coordinates:
        """Текущие координаты сущности."""
        return self._coordinates

    @coordinates.setter
    def coordinates(self, value) -> None:
        """
        Устанавливает новые координаты.

        :param value: новый объект Coordinates.
        :raises TypeError: если value не Coordinates.
        """
        if isinstance(value, Coordinates):
            self._coordinates = value
        else:
            raise TypeError("Присваиваемый тип должен быть Coordinates")
