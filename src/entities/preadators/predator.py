from src.entities.creatures import Creature
from src.entities.herbivores.cow import Cow


class Predator(Creature):
    """Представляет хищника"""

    def __init__(self, coord, hp, speed, satiety, attack_power):
        """
        Инициализирует Predator.

        :param coord: пара координат, где располагается хищник.
        :param hp: хп хищника.
        :param speed: скорость.
        :param satiety: сытость.
        :param attack_power: сила атаки.
        """
        super().__init__(coord, hp, speed, satiety)
        self._attack_power = attack_power
        self._available_food = [Cow]

    def eat(self, smap, creature) -> None:
        """
        Осуществляет поедание существа. Если у жертвы после укуса не осталось хп, она погибает.

        :param smap: ссылка на объект карты симуляции.
        :param creature: существо, которое надо съесть
        :return: None
        """
        creature.hp = creature.hp - self.attack_power
        self.satiety = self.satiety + 20
        if creature.hp <= 0:
            print(
                f"-{type(creature).__name__} die. Coords: {creature.coordinates}. HP: {creature.hp}. satiety: {creature.satiety}")
            smap.remove_entity(creature)

    @property
    def attack_power(self):
        """
        Возвращает силу атаки хищника.

        :return: сила атаки.
        """
        return self._attack_power
