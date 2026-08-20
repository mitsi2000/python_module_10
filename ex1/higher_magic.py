from collections.abc import Callable


def heal(target: str, power: int) -> str:
    return f"Heal restores {target} for {power} HP"


def paralyze(target: str, power: int) -> str:
    return f"Paralyze reduces {target} for {power} FPS"


def condition(target: str, power: int) -> bool:
    return power >= 42


def spell_combiner(
        spell1: Callable[[str, int], str],
        spell2: Callable[[str, int], str]
        ) -> Callable[[str, int], tuple[str, str]]:

    if not callable(spell1) and not callable(spell2):
        raise TypeError("Not callable")

    def spell(target: str, power: int) -> tuple[str, str]:
        return (
                spell1(target, power),
                spell2(target, power)
                )
    return spell


def power_amplifier(
        base_spell: Callable[[str, int], str],
        multiplier: int
        ) -> Callable[[str, int], str]:

    if not callable(base_spell):
        raise TypeError("Not callable")

    def new_spell(target: str, power: int) -> str:
        return f"Original: {power}, Amplified: {power * multiplier}"
    return new_spell


def conditional_caster(
        condition: Callable[[str, int], bool],
        spell: Callable[[str, int], str]
        ) -> Callable[[str, int], str]:

    if not callable(condition) and not callable(spell):
        raise TypeError("Not callable")

    def new_spell(target: str, power: int) -> str:
        if condition(target, power):
            return spell(target, power)
        return "Spell fizzled"
    return new_spell


def spell_sequence(spells: list[Callable[[str, int], str]]
                   ) -> Callable[[str, int], list[str]]:

    if not all([callable(spell) for spell in spells]):
        raise TypeError("spells must be callable")

    def list_spell(target: str, power: int) -> list[str]:
        return [spell(target, power) for spell in spells]
    return (list_spell)


if __name__ == "__main__":
    try:
        print("Testing spell combiner...")
        combined = spell_combiner(heal, paralyze)
        print("Combined spell result: "
              f"{', '.join(combined('Mage', 20))}")
    except Exception as e:
        print(e)

    try:
        print("\nTesting power amplifier")
        amplified = power_amplifier(paralyze, 10)
        print(amplified("Dragon", 5))
    except Exception as e:
        print(e)

    try:
        print("\nTesting conditional caster..")
        conditionned = conditional_caster(condition, paralyze)
        print(conditionned("Human", 50))
    except Exception as e:
        print(e)

    try:
        print("\nTest spell sequence...")
        sequence = spell_sequence([paralyze, heal])
        print(sequence("Org", 15))
    except Exception as e:
        print(e)
