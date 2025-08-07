from src.actions.spawn_actions.spawn_action import SpawnAction
from src.entities.static_objects.grass import Grass
from src.CONFIG import GRASS_RATIO


class SpawnGrass(SpawnAction):
    """Хранит данные, необходимые для спавна травы."""
    @property
    def entity_cls(self) -> Grass:
        """
        Возвращает класс травы.

        :return: Grass
        """
        return Grass

    @property
    def ratio(self) -> float:
        """
        Доля карты (в процентах) для этой сущности.

        :return: процент заполненности карты этой сущностью.
        """
        return GRASS_RATIO
