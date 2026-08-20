from collections.abc import Callable
from typing import Any


def mage_counter() -> Callable[[], int]:
    count: int = 0

    def counter() -> int:
        nonlocal count
        count += 1
        return count
    return counter


def spell_accumulator(initial_power: int) -> Callable[[int], int]:
    power: int = initial_power

    def accumulate(charge: int) -> int:
        nonlocal power
        power += charge
        return power
    return accumulate


def enchantment_factory(enchantment_type: str) -> Callable[[str], str]:
    def enchant(name: str) -> str:
        return f"{enchantment_type} {name}"
    return enchant


def memory_vault() -> dict[str, Callable[..., Any]]:
    memory = {}

    def store(key: str, value: Any) -> None:
        memory[key] = value
        print(f"Store '{key}' = {value}")

    def recall(key: str) -> Any:
        if key in memory:
            print(f"Recall {key} : {memory[key]}")
            return memory[key]
        return "Memory not found"
    return {"store": store,
            "recall": recall}


if __name__ == "__main__":
    print("Testing mage counter...")
    try:
        counter_a = mage_counter()

        for i in range(1, 3):
            print(f"counter_a call {i}: {counter_a()}")
        counter_b = mage_counter()
        print(f"counter_b call {1}: {counter_b()}")
    except Exception as e:
        print(e)

    try:
        print("\nTesting spell accumulator...")
        base = 100
        accumulatator = spell_accumulator(base)
        print(f"Base {base}, add 20: {accumulatator(20)}")
        print(f"Base {base}, add 30: {accumulatator(30)}")
    except Exception as e:
        print(e)

    try:
        print("\nTesting spell enchantment factory...")
        enchantment_1 = enchantment_factory("Flaming")
        enchantment_2 = enchantment_factory("Frozen")
        print(f"{enchantment_1('Sword')}")
        print(f"{enchantment_2('Shield')}")
    except Exception as e:
        print(e)

    try:
        print("\nTesting memory vault...")
        vault = memory_vault()
        vault["store"]("secret", "dragon")
        vault["store"]("level", 10)
        vault["recall"]("secret")
        print(f"Recall 'unknown': {vault['recall']('unknown')}")
    except Exception as e:
        print(e)
