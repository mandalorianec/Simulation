import os
import time

from src.map import Map
from src.coordinates import Coordinates
from src.icons import Icon
from src.CONFIG import DELAY


class Render:
    """Класс для вывода изображения в консоль."""

    def __init__(self, smap: Map):
        """
        Инициализирует Render.

        :param smap: ссылка на объект карты симуляции.
        """
        self._smap = smap
        self._icons = Icon()

    def show_map(self) -> None:
        """Выводит изображение в консоль."""
        time.sleep(DELAY)
        os.system("cls" if os.name == "nt" else "clear")
        print("Для выхода нажмите Ctrl + C", end="\n\n")
        for height in range(self._smap.height):
            for width in range(self._smap.width):
                entity = self._smap.get_entity_at(Coordinates(height, width))
                icon = self._icons.get_icon(entity)
                print(icon, end=" ")
            print()
        print()
