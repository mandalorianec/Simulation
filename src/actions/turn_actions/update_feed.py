from src.actions.action import Action
from src.actions.spawn_actions.spawn_grass import SpawnGrass
from src.actions.spawn_actions.spawn_herbivore import SpawnHerbivore
from src.entities.static_objects.grass import Grass
from src.entities.herbivores.herbivore import Herbivore
from src.CONFIG import GRASS_RATIO, HERBIVORE_RATIO
from src.map import Map


class UpdateFeed(Action):
    """Обновляет еду на карте, расставляя новую."""

    def execute(self, smap: Map) -> None:
        """
        Если осталось меньше 10 процентов корма, происходит доспавн корма

        :param smap: ссылка на объект карты симуляции.
        :return: None
        """
        if len(smap.get_entities_of_type(Grass)) <= int(smap.height * smap.width * GRASS_RATIO / 100 / 10):
            SpawnGrass().execute(smap)
        if len(smap.get_entities_of_type(Herbivore)) <= int(smap.height * smap.width * HERBIVORE_RATIO / 100 / 10):
            SpawnHerbivore().execute(smap)
