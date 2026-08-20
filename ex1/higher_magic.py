from collections.abc import Callable


def frost_bolt(target: str, power: int) -> str:
    return f"Frost bolt chills {target} for {power} damage"


def mend(target: str, power: int) -> str:
    return f"Mend heals {target} for {power} HP"


def has_enough_focus(target: str, power: int) -> bool:
    return power >= 30


def spell_combiner(
        spell1: Callable[[str, int], str],
        spell2: Callable[[str, int], str],
        ) -> Callable[[str, int], tuple[str, str]]:
    if not callable(spell1) or not callable(spell2):
        raise TypeError("Both spells must be callable")

    def merged(target: str, power: int) -> tuple[str, str]:
        return spell1(target, power), spell2(target, power)

    return merged


def power_amplifier(
        base_spell: Callable[[str, int], str],
        multiplier: int,
        ) -> Callable[[str, int], str]:
    if not callable(base_spell):
        raise TypeError("base_spell must be callable")

    def amplified(target: str, power: int) -> str:
        return (f"Original: {power}, "
                f"Amplified: {power * multiplier}")

    return amplified


def conditional_caster(
        condition: Callable[[str, int], bool],
        spell: Callable[[str, int], str],
        ) -> Callable[[str, int], str]:
    if not callable(condition) or not callable(spell):
        raise TypeError("condition and spell must be callable")

    def guarded(target: str, power: int) -> str:
        if condition(target, power):
            return spell(target, power)
        return "Spell fizzled"

    return guarded


def spell_sequence(
        spells: list[Callable[[str, int], str]],
        ) -> Callable[[str, int], list[str]]:
    if not all(callable(spell) for spell in spells):
        raise TypeError("every spell must be callable")

    def chain(target: str, power: int) -> list[str]:
        return [spell(target, power) for spell in spells]

    return chain


if __name__ == "__main__":
    print("Testing spell combiner...")
    try:
        duo = spell_combiner(frost_bolt, mend)
        first, second = duo("Golem", 18)
        print(f"Combined spell result: {first}, {second}")
    except Exception as error:
        print(error)

    print("\nTesting power amplifier...")
    try:
        overcharged = power_amplifier(frost_bolt, 4)
        print(overcharged("Golem", 12))
    except Exception as error:
        print(error)

    print("\nTesting conditional caster...")
    try:
        guarded_mend = conditional_caster(has_enough_focus, mend)
        print(guarded_mend("Apprentice", 45))
        print(guarded_mend("Apprentice", 10))
    except Exception as error:
        print(error)

    print("\nTesting spell sequence...")
    try:
        combo = spell_sequence([frost_bolt, mend])
        print(combo("Sentinel", 22))
    except Exception as error:
        print(error)
