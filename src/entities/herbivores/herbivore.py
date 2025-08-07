from src.entities.creatures import Creature
from src.entities.static_objects.grass import Grass


class Herbivore(Creature):
    """Представляет травоядное."""

    def __init__(self, coord, hp, speed, satiety):
        """
        Инициализирует Herbivore.

        :param coord: пара координат, где располагается травоядное.
        :param hp: хп траяводного.
        :param speed: скорость.
        :param satiety: сытость.
        """
        super().__init__(coord, hp, speed, satiety)
        self._available_food = [Grass]

    def eat(self, smap, entity) -> None:
        """
        Осуществляет поедание травы травоядным.

        :param smap: ссылка на объект карты симуляции.
        :param entity: трава
        :return: None
        """
        smap.remove_entity(entity)
        self.hp += 10
        self.satiety = self.satiety + 15
