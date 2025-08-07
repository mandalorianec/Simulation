from src.entities.entity import Entity


class Icon:
    """Хранит прессеты иконок существ для отрисовки"""
    def __init__(self):
        """Инициализирует Icon."""
        self._icons = {
            "Cow": "🐮",
            "Wolf": "🐺",
            "Rock": "🗻",
            "Grass": "🌿",
            "Ground": "🟫",
        }
        # self._icons = {
        #     "Cow": "C",
        #     "Wolf": "W",
        #     "Rock": "^",
        #     "Grass": "G",
        #     "Ground": "·",
        # }

    def get_icon(self, entity: Entity) -> str:
        """
        Возвращает символ, соответствующий entity.

        :param entity: существо, для которого требется символ.
        :return: символ, соответствующий entity.
        """
        if entity is None:
            return self._icons.get("Ground")
        return self._icons.get(type(entity).__name__)
