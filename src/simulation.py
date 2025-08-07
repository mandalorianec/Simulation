import sys

from src.map import Map
from src.render import Render
from src.actions.init_actions.place_entities import PlaceEntities
from src.actions.turn_actions.update_feed import UpdateFeed
from src.actions.turn_actions.move_creatures import MoveCreatures


class Simulation:
    """Представляет симуляцию животного мира"""

    def __init__(self, height, width):
        """
        Инициализирует Simulation.

        :param height: высота карты симуляции.
        :param width: ширина карты симуляции.
        """
        self._smap = Map(height, width)
        self._move_count = 0
        self._init_actions = [PlaceEntities()]
        self._turn_actions = [MoveCreatures(), UpdateFeed()]

        self._render = Render(self._smap)

    def next_turn(self) -> None:
        """
        Делает следующий шаг в симуляции. Выполняет действия из _turn_actions.

        :return: None
        """
        self._move_count += 1
        for action in self._turn_actions:
            action.execute(self._smap)

    def start_simulation(self) -> None:
        """
        Запускает бесконечный цикл симуляции.

        :return: None
        """
        for action in self._init_actions:
            action.execute(self._smap)
        self._render.show_map()
        while True:
            try:
                self.next_turn()
                self._render.show_map()
            except KeyboardInterrupt:
                print("Вы вышли из симуляции")
                sys.exit(0)
