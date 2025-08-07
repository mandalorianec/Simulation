from src.actions.spawn_actions.spawn_action import SpawnAction
from src.CONFIG import PREDATOR_RATIO
from src.entities.preadators.wolf import Wolf
import random


class SpawnPredator(SpawnAction):
    """Хранит данные, необходимые для спавна хищника."""

    @property
    def entity_cls(self) -> Wolf:
        """
        Возвращает класс волка.
        :return: Wolf
        """
        return Wolf

    @property
    def ratio(self) -> float:
        """
        Доля карты (в процентах) для этой сущности.

        :return: процент заполненности карты этой сущностью.
        """
        return PREDATOR_RATIO

    def make_args(self) -> tuple[int, int, int, int]:
        """
        Создаёт параметры для спавна волка.

        :return: кортеж из int.
        """
        speed = random.randint(1, 5)
        attack_power = random.randint(10, 50)
        return 100, speed, 100, attack_power
