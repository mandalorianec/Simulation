from src.actions.spawn_actions.spawn_action import SpawnAction
from src.CONFIG import ROCK_RATIO
from src.entities.static_objects.rock import Rock


class SpawnRock(SpawnAction):
    """Хранит данные, необходимые для спавна камня."""

    @property
    def entity_cls(self) -> Rock:
        """
        Возвращает класс камня.

        :return: Rock
        """
        return Rock

    @property
    def ratio(self) -> float:
        """
        Доля карты (в процентах) для этой сущности.

        :return: процент заполненности карты этой сущностью.
        """
        return ROCK_RATIO
