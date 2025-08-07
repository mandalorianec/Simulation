from src.entities.preadators.predator import Predator


class Wolf(Predator):
    """Представляет волка."""
    def __init__(self, coord, hp, speed, satiety, attact_power):
        """
        Инициализирует Wolf.

        :param coord: пара координат, где располагается волк.
        :param hp: хп волка.
        :param speed: скорость.
        :param satiety: сытость.
        :param attact_power: сила атаки.
        """
        super().__init__(coord, hp, speed, satiety, attact_power)
