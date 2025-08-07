from src.coordinates import Coordinates


class CoordianteUtils:
    """Вспомогательные инструменты для работы с координатами."""

    @staticmethod
    def get_neighbours(coord: Coordinates, height, width) -> list[Coordinates]:
        """
        Ищет соседей для пары координат.
        :param coord: пара координат, для которых надо найти соседей.
        :param height: высота карты симуляции.
        :param width: ширина карты симуляции.
        :return:
        """
        neighbours = []
        for dheight in range(-1, 2):
            for dwidth in range(-1, 2):
                if dheight == 0 and dwidth == 0:
                    continue
                new_height = coord.height + dheight
                new_width = coord.width + dwidth
                if 0 <= new_height < height and 0 <= new_width < width:
                    neighbours.append(Coordinates(new_height, new_width))
        return neighbours
