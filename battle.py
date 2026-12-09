from ex3.factory import CreatureFactory, FlameFactory, TransformCreatureFactory


def test_factory(factory: CreatureFactory) -> None:
    print("Testing factory")
    for creature in (factory.create_base(), factory.create_evolved()):
        print(creature.describe())
        print(creature.attack())


def battle_factory(first: CreatureFactory, second: CreatureFactory) -> None:
    print()
    print("Testing battle")
    first_creature = first.create_base()
    second_creature = second.create_base()
    print(first_creature.describe())
    print("vs")
    print(second_creature.describe())
    print("FIGHT!!!")
    print(first_creature.attack())
    print(second_creature.attack())


if __name__ == "__main__":
    test_factory(FlameFactory())
    print()
    test_factory(TransformCreatureFactory())
    battle_factory(FlameFactory(), TransformCreatureFactory())
a