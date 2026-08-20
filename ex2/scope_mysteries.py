from collections.abc import Callable
from typing import Any


def mage_counter() -> Callable[[], int]:
    tally = 0

    def tick() -> int:
        nonlocal tally
        tally += 1
        return tally

    return tick


def spell_accumulator(initial_power: int) -> Callable[[int], int]:
    reserve = initial_power

    def charge(amount: int) -> int:
        nonlocal reserve
        reserve += amount
        return reserve

    return charge


def enchantment_factory(enchantment_type: str) -> Callable[[str], str]:
    def apply(item_name: str) -> str:
        return f"{enchantment_type} {item_name}"

    return apply


def memory_vault() -> dict[str, Callable[..., Any]]:
    vault: dict[str, Any] = {}

    def store(key: str, value: Any) -> None:
        vault[key] = value
        print(f"Store '{key}' = {value}")

    def recall(key: str) -> Any:
        if key in vault:
            print(f"Recall {key} : {vault[key]}")
            return vault[key]
        return "Memory not found"

    return {"store": store, "recall": recall}


if __name__ == "__main__":
    print("Testing mage counter...")
    try:
        counter_one = mage_counter()
        print(f"counter_one call 1: {counter_one()}")
        print(f"counter_one call 2: {counter_one()}")
        counter_two = mage_counter()
        print(f"counter_two call 1: {counter_two()}")
    except Exception as error:
        print(error)

    print("\nTesting spell accumulator...")
    try:
        base = 80
        accumulator = spell_accumulator(base)
        print(f"Base {base}, add 15: {accumulator(15)}")
        print(f"Base {base}, add 25: {accumulator(25)}")
    except Exception as error:
        print(error)

    print("\nTesting enchantment factory...")
    try:
        flaming = enchantment_factory("Flaming")
        frozen = enchantment_factory("Frozen")
        print(flaming("Axe"))
        print(frozen("Buckler"))
    except Exception as error:
        print(error)

    print("\nTesting memory vault...")
    try:
        vault = memory_vault()
        vault["store"]("rune", "phoenix")
        vault["store"]("tier", 3)
        vault["recall"]("rune")
        print(f"Recall 'ghost': {vault['recall']('ghost')}")
    except Exception as error:
        print(error)
