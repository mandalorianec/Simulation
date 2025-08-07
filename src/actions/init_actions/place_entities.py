from src.actions.action import Action
from src.actions.spawn_actions.spawn_grass import SpawnGrass
from src.actions.spawn_actions.spawn_herbivore import SpawnHerbivore
from src.actions.spawn_actions.spawn_predator import SpawnPredator
from src.actions.spawn_actions.spawn_rock import SpawnRock
from src.map import Map


class PlaceEntities(Action):
    """Размещает изначальных существ на карте."""

    def execute(self, smap: Map) -> None:
        actions = [SpawnGrass(), SpawnHerbivore(), SpawnPredator(), SpawnRock()]
        for action in actions:
            action.execute(smap)
