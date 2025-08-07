from src.coordinates import Coordinates
from src.entities.entity import Entity
from src.map import Map
from collections import deque
from src.utils.coordinate_utils import CoordianteUtils


class PathFinder:
    """В классе реализован алгоритм BFS."""

    @staticmethod
    def get_best_route(smap: Map, start: Coordinates, food: list[Entity]) -> list:
        """
        Строит маршрут до ближайшей еды.
        :param smap: ссылка на объект карты симуляции.
        :param start: начальная пара координат, откуда строится маршрут.
        :param food: список доступной животному еды.
        :return: список пар координат, которые надо пройти до еды.
        """
        if smap.get_entity_at(start) in food:
            return []
        q = deque([(start, [start])])
        visited = set()
        while q:
            (point, route) = q.popleft()
            if point in visited:
                continue
            visited.add(point)
            height, width = point.height, point.width
            neighbours = CoordianteUtils.get_neighbours(Coordinates(height, width), smap.height, smap.width)
            for neighbour in neighbours:
                if smap.has_entity_at(neighbour) and smap.get_entity_at(neighbour).__class__ in food:
                    return (route + [neighbour])[1:]
                elif not smap.has_entity_at(neighbour):
                    q.append((neighbour, route + [neighbour]))
        return []

    @staticmethod
    def get_goal_coord(creature, best_r: list):
        if len(best_r) > 0:
            if creature.speed < len(best_r):
                goal_coord = best_r[creature.speed - 1]
            else:
                goal_coord = best_r[-1]
            return goal_coord
        else:
            return 0
