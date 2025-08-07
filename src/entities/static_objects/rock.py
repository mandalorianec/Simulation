from src.entities.entity import Entity


class Rock(Entity):
    """Представляет камень."""

    def __init__(self, coord):
        """
        Инициализирует Rock.

        :param coord: пара координат, где располагается камень.
        """
        super().__init__(coord)
