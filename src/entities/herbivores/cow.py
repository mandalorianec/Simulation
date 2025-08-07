from src.entities.herbivores.herbivore import Herbivore


class Cow(Herbivore):
    """Представляет корову."""
    def __init__(self, coord, hp, speed, satiety):
        """
        Инициализирует Cow.

        :param coord: пара координат, где располагается корова.
        :param hp: хп коровы.
        :param speed: скорость.
        :param satiety: сытость.
        """
        super().__init__(coord, hp, speed, satiety)
