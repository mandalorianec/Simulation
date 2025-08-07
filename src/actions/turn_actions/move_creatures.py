from src.actions.action import Action
from src.map import Map
from src.entities.creatures import Creature


class MoveCreatures(Action):
    """Совершает ход за каждое существо."""

    def execute(self, smap: Map) -> None:
        """

        :param smap: ссылка на объект карты симуляции.
        :return: None
        """
        creatures = smap.get_entities_of_type(Creature)
        for creature in creatures:
            """
            Если координанаты существа совпадают с фактическими, делаем make_move. 
            При съедании существа на его координаты перемещается другое существо,
            но при этом съеденное существо остаётся в creatures.
            """
            if smap.get_entity_at(creature.coordinates) is creature:
                creature.make_move(smap)
