from abc import ABC, abstractmethod
from ex3.creature import Creature
from .errors import StrategyError


class BattleStrategy(ABC):

    name: str = "Abstract"

    @abstractmethod
    def act(self, creature: Creature) -> None:
        pass

    @abstractmethod
    def is_valid(self, creature: Creature) -> bool:
        pass

    def check(self, creature: Creature) -> None:
        if not self.is_valid(creature):
            raise StrategyError(f"Invalid Creature '{creature.name}'"
                                f" for this {self.name.lower()} strategy")
