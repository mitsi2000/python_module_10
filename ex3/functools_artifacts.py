from collections.abc import Callable
from functools import lru_cache, partial, reduce, singledispatch
from operator import add, mul
from typing import Any


def spell_reducer(spells: list[int], operation: str) -> int:
    if not spells:
        return 0

    operations: dict[str, Callable[[int, int], int]] = {
        "add": add,
        "multiply": mul,
        "max": max,
        "min": min,
    }

    if operation not in operations:
        raise ValueError(f"Unknown operation: {operation}")

    return reduce(operations[operation], spells)


def partial_enchanter(
        base_enchantment: Callable[[int, str, str], str],
        ) -> dict[str, Callable[[str], str]]:
    return {
        "fire": partial(base_enchantment, 50, "fire"),
        "ice": partial(base_enchantment, 50, "ice"),
        "earth": partial(base_enchantment, 50, "earth"),
    }


@lru_cache
def memoized_fibonacci(n: int) -> int:
    if n < 0:
        raise ValueError(f"n must be positive or zero, got: {n}")
    if n <= 1:
        return n
    return memoized_fibonacci(n - 1) + memoized_fibonacci(n - 2)


def spell_dispatcher() -> Callable[[Any], str]:
    @singledispatch
    def cast(spell: Any) -> str:
        return "Unknown spell type"

    @cast.register(int)
    def _(spell: int) -> str:
        return f"Damage spell: {spell}"

    @cast.register(str)
    def _(spell: str) -> str:
        return f"Enchantment: {spell}"

    @cast.register(list)
    def _(spell: list[Any]) -> str:
        return f"Multi-cast: {len(spell)} spells"

    return cast


if __name__ == "__main__":
    print("Testing spell reducer...")
    try:
        print(f"Sum: {spell_reducer([15, 25, 35, 25], 'add')}")
        print(f"Product: {spell_reducer([10, 12, 5], 'multiply')}")
        print(f"Max: {spell_reducer([9, 61, 44], 'max')}")
    except Exception as error:
        print(error)

    print("\nTesting partial enchanter...")
    try:
        def imbue(power: int, element: str, target: str) -> str:
            return (f"{target} receives a {element}"
                    f" enchantment with power {power}.")

        variants = partial_enchanter(imbue)
        print(variants["fire"]("Blade"))
        print(variants["ice"]("Shard"))
        print(variants["earth"]("Golem"))
    except Exception as error:
        print(error)

    print("\nTesting memoized fibonacci...")
    try:
        for n in (0, 1, 10, 15):
            print(f"Fib({n}): {memoized_fibonacci(n)}")
    except Exception as error:
        print(error)

    print("\nTesting spell dispatcher...")
    try:
        cast = spell_dispatcher()
        print(cast(42))
        print(cast("Fireball"))
        print(cast([1, 2, 3]))
        print(cast({"unknown"}))
    except Exception as error:
        print(error)
