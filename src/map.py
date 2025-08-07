from random import randrange
from src.coordinates import Coordinates
from src.entities.entity import Entity


class Map:
    """Карта симуляции, реализованная через словарь."""

    def __init__(self, heigth: int, width: int):
        """Инициализирует Map"""
        self._height = heigth
        self._width = width
        self._entities: dict[Coordinates, Entity] = dict()

    def get_random_empty_coords(self) -> Coordinates:
        """
        Возвращает любую пустую пару координат.
        :return: пара координат.
        """
        attempts = 0
        while True:
            height, width = randrange(self._height), randrange(self._width)
            if not self.has_entity_at(Coordinates(height, width)):
                return Coordinates(height, width)
            attempts += 1
            if attempts >= self._height * self._width:
                raise ValueError("Свободных мест нет")

    def add_entity(self, entity: Entity) -> None:
        """
        Добавляет существо на карту.
        :param entity: существо, в котором уже заданы координаты.
        """
        if self.has_entity_at(entity.coordinates):
            raise ValueError(f"{entity.coordinates} уже заняты")
        self._entities[entity.coordinates] = entity

    def get_all_entities(self) -> None:
        """Возвращает список всех существ на карте."""
        return self._entities.values()

    def remove_entity(self, entity: Entity) -> None:
        """
        Удаляет существо с карты.
        :param entity: существо, которое надо удалить.
        """
        del self._entities[entity.coordinates]

    def get_entity_at(self, coord: Coordinates) -> Entity:
        """
        Возвращает существо по координатам.
        :param coord: пара координат.
        :return: существо, которое надо найти.
        """
        return self._entities.get(coord)

    def has_entity_at(self, coord) -> None:
        """
        Проверяет наличие существа по координатам.
        :param coord: пара координат.
        :return: если координата занята - false, иначе - true.
        """
        return coord in self._entities.keys()

    def get_entities_of_type(self, entity_type) -> list:
        """
        Возвращает существ по классу.
        :param entity_type: класс, к которому должно принадлежать существо.
        :return: список существ данного класса.
        """
        return [e for e in self._entities.values() if isinstance(e, entity_type)]

    @property
    def height(self):
        return self._height

    @property
    def width(self):
        return self._width
