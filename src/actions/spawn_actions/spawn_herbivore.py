from src.actions.spawn_actions.spawn_action import SpawnAction
from src.CONFIG import HERBIVORE_RATIO
from src.entities.herbivores.cow import Cow
import random


class SpawnHerbivore(SpawnAction):
    """Хранит данные, необходимые для спавна травоядного."""
    @property
    def entity_cls(self) -> Cow:
        """
        Возвращает класс коровы.
        :return: Cow
        """
        return Cow

    @property
    def ratio(self) -> float:
        """
        Доля карты (в процентах) для этой сущности.

        :return: процент заполненности карты этой сущностью.
        """
        return HERBIVORE_RATIO

    def make_args(self) -> tuple[int, int, int, int]:
        """
        Создаёт параметры для спавна коровы.

        :return: кортеж из int.
        """
        speed = random.randint(1, 5)
        return 100, speed, 100
