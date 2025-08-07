import abc

from src.actions.action import Action
from src.map import Map


class SpawnAction(Action, metaclass=abc.ABCMeta):
    """Осуществляет спавн существ в зависимости от их количества."""

    def execute(self, smap: Map):
        target = int(smap.height * smap.width * self.ratio / 100)
        current = len(smap.get_entities_of_type(self.entity_cls))
        while current < target:
            coord = smap.get_random_empty_coords()
            args = self.make_args()
            smap.add_entity(self.entity_cls(coord, *args))
            current += 1

    @property
    @abc.abstractmethod
    def entity_cls(self):
        # """Класс сущности для спавна, например Grass, Cow, Wolf…"""
        """
        Класс сущности для спавна, например Grass, Cow, Wolf.

        :return: объект для спавна (Grass, Cow, Wolf, Rock).
        """
        pass

    @property
    @abc.abstractmethod
    def ratio(self) -> float:
        """
        Доля карты (в процентах) для этой сущности.

        :return: процент заполненности карты этой сущностью.
        """
        pass

    def make_args(self):
        """
        Параметры конструктора (кроме координат). По умолчанию — пустой кортеж.

        :return: кортеж из аргументов, необходимых для создания существа.
        """
        return ()
