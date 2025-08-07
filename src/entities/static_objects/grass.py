from src.entities.entity import Entity


class Grass(Entity):
    """Представляет траву."""

    def __init__(self, coord):
        """
        Инициализирует Grass.

        :param coord: пара координат, где располагается трава.
        """
        super().__init__(coord)
