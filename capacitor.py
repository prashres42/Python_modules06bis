from ex3.factory import TransformCreatureFactory
from ex3.capability import TransformCapability
from ex3.creature import Creature


def transform_factory(creature: Creature) -> None:
    print(creature.describe())
    print(creature.attack())
    if isinstance(creature, TransformCapability):
        print(creature.transform())
        print(creature.attack())
        print(creature.revert())


if __name__ == "__main__":
    print("Testing Creature with transform capability")
    print(" base")
    transform_factory(TransformCreatureFactory().create_base())
    print(" evolved")
    transform_factory(TransformCreatureFactory().create_evolved())
a