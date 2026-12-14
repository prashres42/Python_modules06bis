from ex3 import CreatureFactory, FlameFactory, TransformCreatureFactory
from ex4 import (AggressiveStrategy, BattleStrategy, NormalStrategy,
                 StrategyError)

opponent = tuple[CreatureFactory, BattleStrategy]


def battle(opponents: list[opponent]) -> None:
    fighters = [(factory.create_base(), strategy)
                for factory, strategy in opponents]
    print("***Tournament***")
    print(f"{len(fighters)} opponents involved\n")
    try:
        for i in range(len(fighters)):
            for j in range(i + 1, len(fighters)):
                first, first_strategy = fighters[i]
                second, second_strategy = fighters[j]
                print("*Battle*")
                print(first.describe())
                print("vs")
                print(second.describe())
                print("now fight!!")
                first_strategy.act(first)
                second_strategy.act(second)
                print()
    except StrategyError as e:
        print(f"Battle error, aborting tournament: {e}")


def run(title: str, opponents: list[opponent]) -> None:
    print(title)
    labels = [f"({factory.create_base().name}+{strategy.name})"
              for factory, strategy in opponents]
    print(f" [{', '.join(labels)}]")
    battle(opponents)


if __name__ == "__main__":
    flame = FlameFactory()
    shifters = TransformCreatureFactory()
    normal = NormalStrategy()
    aggressive = AggressiveStrategy()

    run("Tournament 0 (basic)", [(flame, normal), (shifters, aggressive)])
    print()
    run("Tournament 1 (error)", [(shifters, aggressive), (flame, aggressive)])
    print()
    run("Tournament 2 (multiple)",
        [(flame, normal), (shifters, aggressive), (shifters, normal)])
