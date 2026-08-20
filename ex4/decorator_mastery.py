import time
from collections.abc import Callable
from functools import wraps
from typing import Any


def spell_timer(func: Callable[..., Any]) -> Callable[..., Any]:
    @wraps(func)
    def wrapper(*args: Any, **kwargs: Any) -> Any:
        print(f"Casting {func.__name__}...")
        start = time.perf_counter()
        result = func(*args, **kwargs)
        elapsed = time.perf_counter() - start
        print(f"Spell completed in {elapsed:.3f} seconds")
        return result

    return wrapper


def power_validator(min_power: int) -> Callable[..., Any]:
    def decorator(func: Callable[..., Any]) -> Callable[..., Any]:
        @wraps(func)
        def wrapper(*args: Any, **kwargs: Any) -> Any:
            if "power" in kwargs:
                power = kwargs["power"]
            elif args and isinstance(args[0], int):
                power = args[0]
            else:
                power = args[2]

            if power >= min_power:
                return func(*args, **kwargs)
            return "Insufficient power for this spell"

        return wrapper

    return decorator


def retry_spell(max_attempts: int) -> Callable[..., Any]:
    def decorator(func: Callable[..., Any]) -> Callable[..., Any]:
        @wraps(func)
        def wrapper(*args: Any, **kwargs: Any) -> Any:
            for attempt in range(1, max_attempts + 1):
                try:
                    return func(*args, **kwargs)
                except Exception:
                    if attempt < max_attempts:
                        print("Spell failed, retrying... "
                              f"(attempt {attempt}/{max_attempts})")
            return f"Spell casting failed after {max_attempts} attempts"

        return wrapper

    return decorator


@power_validator(15)
def channel(power: int, target: str) -> str:
    return f"Channeling {power} into {target}"


@retry_spell(3)
def unstable_bolt(target: str, power: int) -> str:
    if power >= 10:
        raise ValueError("Bolt destabilized, power must be < 10")
    print("Zzzap, contact made!")
    return f"{target} struck for {power} secondes"


@spell_timer
def fireball(spell_name: str) -> str:
    time.sleep(0.101)
    return f"{spell_name} cast!"


class MageGuild:

    @staticmethod
    def validate_mage_name(name: str) -> bool:
        if len(name) < 3:
            return False
        return all(char.isalpha() or char.isspace() for char in name)

    @power_validator(10)
    def cast_spell(self, spell_name: str, power: int = 12) -> str:
        return f"Successfully cast {spell_name} with {power} power"


if __name__ == "__main__":
    print("Testing spell timer...")
    try:
        print(f"Result: {fireball('fireball')}")
    except Exception as error:
        print(error)

    print("\nTesting retrying spell...")
    try:
        print(unstable_bolt("Golem", 4))
        print(unstable_bolt("Golem", 45))
    except Exception as error:
        print(error)

    print("\nTesting power validator...")
    try:
        print(channel(20, "Sentinel"))
    except Exception as error:
        print(error)

    print("\nTesting MageGuild...")
    try:
        print(MageGuild.validate_mage_name("Elowen Vance"))
        print(MageGuild.validate_mage_name("X7"))
        guild_member = MageGuild()
        print(guild_member.cast_spell("Lightning", 15))
        print(guild_member.cast_spell("Whisper", 6))
    except Exception as error:
        print(error)
