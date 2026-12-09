from .strategy import BattleStrategy
from ex3.flame import Creature
from ex3.transform import TransformCapability


class NormalStrategy(BattleStrategy):
    name = "Normal"

    def is_valid(self, creature: Creature) -> bool:
        return True

    def act(self, creature: Creature) -> None:
        self.check(creature)
        print(creature.attack())


class AggresiveStrategy(BattleStrategy):
    name = "Aggresive"

    def is_valid(self, creature: Creature) -> bool:
        return isinstance(creature, TransformCapability)

    def act(self, creature: Creature) -> None:
        self.check(creature)
        if isinstance(creature, TransformCapability):
            print(creature.transform())
            print(creature.attack())
            print(creature.revert())
