from src.coordinates import Coordinates
from src.entities.entity import Entity
from src.path_finder import PathFinder
from src.map import Map


class Creature(Entity):
    """Класс для живых существ"""

    def __init__(self, coord, hp: int, speed: int, satiety: int):
        """
        Инициализирует Creature.

        :param coord: пара координат, на которых располагается существо.
        :param hp: хп существа.
        :param speed: скорость существа.
        :param satiety: сытость существа.
        :return: None
        """
        super().__init__(coord)
        self._hp = hp
        self._speed = speed
        self._satiety = satiety
        self._available_food = []

    def move_to_coord(self, smap: Map, goal_coord: Coordinates) -> None:
        """
        Передвигает существо на goal_coord.

        :param smap: ссылка на объект карты симуляции.
        :param goal_coord: пара координат, куда надо передвинуть существо.
        :return: None
        """
        smap.remove_entity(self)
        self.coordinates = goal_coord
        smap.add_entity(self)

    def make_move(self, smap: Map) -> None:
        """
        Делает 1 игровой ход.

        :param smap: ссылка на объект карты симуляции.
        :return: None
        """
        self._decrease_satiety(smap)
        if self.satiety == 0:
            return
        best_r = PathFinder.get_best_route(smap, self.coordinates, self.available_food)

        goal_coord = PathFinder.get_goal_coord(self, best_r)

        if goal_coord:
            if smap.has_entity_at(goal_coord) and type(smap.get_entity_at(goal_coord)) in self._available_food:
                if len(best_r) > 1:
                    self.move_to_coord(smap, best_r[-2])
                self.eat(smap, smap.get_entity_at(goal_coord))
            if not smap.has_entity_at(goal_coord):
                self.move_to_coord(smap, goal_coord)

    def _decrease_satiety(self, smap) -> None:
        """
        Уменьшает сытость существу.

        :param smap: ссылка на объект карты симуляции.
        :return: None
        """
        self.satiety = self.satiety - 10
        if self.satiety == 0:
            self.hp = self.hp - 10
        if self.hp == 0:
            smap.remove_entity(self)

    def eat(self, smap: Map, entity: Entity):
        """Реализует логику поедания для существа."""
        pass

    @property
    def hp(self) -> int:
        """
        Текущие очки здоровья (0–100).
        :return: хп существа.
        """
        return self._hp

    @hp.setter
    def hp(self, value) -> None:
        """
        Устанавливает очки здоровья, обрезая в диапазон 0–100.
        :param value: новое значение хп.
        :raises ValueError: если value не является int.
        :return: None
        """
        if not isinstance(value, int):
            raise ValueError("ХП должно быть int")
        self._hp = max(min(value, 100), 0)

    @property
    def speed(self) -> int:
        """
        Текущая скорость (> 0).
        :return: скорость существа.
        """
        return self._speed

    @speed.setter
    def speed(self, value) -> None:
        """
        Устанавливает скорость.

        :param value: новое значение скорости, должно быть > 0.
        :raises ValueError: если value ≤ 0 или не int.
        :return: None
        """
        if not isinstance(value, int) or value <= 0:
            raise ValueError("Скорость должна быть положительным int")
        self._speed = value

    @property
    def satiety(self) -> int:
        """
        Текущий уровень сытости.

        :return: уровень сытости.
        """
        return self._satiety

    @satiety.setter
    def satiety(self, value) -> None:
        """
        Устанавливает сытость, обрезая в диапазон 0–100.

        :param value: новое значение сытости.
        :raises ValueError: если value не int.
        """
        if not isinstance(value, int):
            raise ValueError("Сытость должно быть int")
        self._satiety = max(min(value, 100), 0)

    @property
    def available_food(self) -> tuple[type[Entity], ...]:
        """Кортеж классов сущностей, которые это существо может съесть."""
        return tuple(self._available_food)
