from collections.abc import Callable
from functools import reduce, partial, lru_cache, singledispatch
from operator import add, mul
from typing import Any


def spell_reducer(spells: list[int], operation: str) -> int:
    if len(spells) == 0:
        return 0
    if operation == "add":
        return reduce(add, spells)
    elif operation == "multiply":
        return reduce(mul, spells)
    elif operation == "max":
        return reduce(max, spells)
    elif operation == "min":
        return reduce(min, spells)
    else:
        raise Exception("Unkow operation")


def partial_enchanter(
        base_enchantment: Callable[[int, str, str], str]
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
    def spell_type(spell: Any) -> str:
        return "Unknow spell type"

    @spell_type.register(int)
    def _(spell: int) -> str:
        return f"Damage spell: {spell}"

    @spell_type.register(str)
    def _(spell: str) -> str:
        return f"Enchantment: {spell}"

    @spell_type.register(list)
    def _(spell: list[Any]) -> str:
        return f"Multi-cast: {len(spell)}"

    return spell_type


if __name__ == "__main__":
    try:
        print("Testing spell reducer...")
        print(f"Sum: {spell_reducer([20, 30, 40, 20], 'add')}")
        print(f"Product: {spell_reducer([20, 20, 60], 'multiply')}")
        print(f"Max: {spell_reducer([8, 54, 36], 'max')}")
        print(f"Max: {spell_reducer([8, 54, 36], 'maxit')}")
    except Exception as e:
        print(e)

    try:
        print("\nTesting base enchantment...")

        def base_enchantment(power: int, element: str, target: str) -> str:
            return (f"{target} receives a {element}"
                    f" enchantment with power {power}.")

        partialenchanter = partial_enchanter(base_enchantment)
        print(f"{partialenchanter['fire']('Flameling')}")
        print(f"{partialenchanter['ice']('Iceling')}")
        print(f"{partialenchanter['earth']('Golem')}")
    except Exception as e:
        print(e)

    try:
        print("\nMemoized fibonacci...")
        print(f"Fib(0): {memoized_fibonacci(0)}")
        print(f"Fib(1): {memoized_fibonacci(1)}")
        print(f"Fib(10): {memoized_fibonacci(10)}")
    except Exception as e:
        print(e)

    try:
        print("\nTesting spell dispatcher...")
        spell_type = spell_dispatcher()
        print(spell_type(42))
        print(spell_type("Fireball"))
        print(spell_type([1, 2, 3]))
        print(spell_type({"uknow", "test"}))
    except Exception as e:
        print(e)
