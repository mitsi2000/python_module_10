from functools import wraps
from typing import Any
from collections.abc import Callable
import time


def spell_timer(func: Callable[..., Any]) -> Callable[..., Any]:

    @wraps(func)
    def wrapper(*args: Any, **kwargs: Any) -> Any:
        print(f"Casting {func.__name__}...")
        begin = time.perf_counter()
        spell: str = func(*args, **kwargs)
        end = time.perf_counter()
        print(f"Spell completed in {(end - begin):.3f} seconds")
        return spell

    return wrapper


def power_validator(min_power: int) -> Callable[..., Any]:
    def decorator(func: Callable[..., Any]) -> Any:
        @wraps(func)
        def wrapper(*args: Any, **kwargs: Any) -> Any:
            if "power" in kwargs:
                power: int = kwargs["power"]
            elif isinstance(args[0], int):
                power = args[0]
            else:
                power = args[2]
            if power >= min_power:
                spell: str = func(*args, **kwargs)
                return spell
            else:
                return "Insufficient power for this spell"
        return wrapper
    return decorator


@power_validator(10)
def attack(power: int, target: str) -> None:
    print(f"Dracofeu {target} carapuce with {power} hit")


def retry_spell(max_attempts: int) -> Callable[..., Any]:
    def decorator(func: Callable[..., Any]) -> Callable[..., Any]:
        @wraps(func)
        def wrapper(*args: Any, **kwargs: Any) -> Any:
            for i in range(max_attempts):
                try:
                    return func(*args, **kwargs)
                except Exception:
                    if i < max_attempts - 1:
                        print("Spell failed, retrying...", end=" ")
                        print(f"(attempt {i + 1}/{max_attempts})")

            return f"Spell casting failed after {max_attempts} attempts"

        return wrapper

    return decorator


class MageGuild:

    @staticmethod
    def validate_mage_name(name: str) -> bool:
        if len(name) < 3:
            return False
        for char in name:
            if not char.isspace() and not char.isalpha():
                return False
        return True

    @power_validator(10)
    def cast_spell(self, spell_name: str, power: int = 12) -> str:
        return f"Sucessfully cast {spell_name} with {power} power"


@spell_timer
def fireball(spell_name: str) -> str:
    time.sleep(0.101)
    return f"{spell_name} cast!"


@retry_spell(3)
def paralyze(target: str, power: int) -> str:
    if power >= 10:
        raise ValueError("Spell failed power must be < 10")
    print("Waaaaagh spelled !")
    return f"{target} paralyze for {power} secondes"


if __name__ == "__main__":
    try:
        print("Testing spell time...")
        print(f"Result: {fireball('fireball')} cast!")
    except Exception as e:
        print(e)
    try:
        print("\nTesting retrying spell...")
        print(paralyze("Paralyze", 4))
        print(f"\n{paralyze('No paralyze', 42)}")
    except Exception as e:
        print(e)

    print("\nTest power validator")
    attack(11, "carapuce")

    try:
        print("\nTesting MageGuild...")
        print(MageGuild.validate_mage_name("Julius Novacrono"))
        print(MageGuild.validate_mage_name("Ben10"))
        mage: MageGuild = MageGuild()
        print(mage.cast_spell("Bankai", 10))
        print(mage.cast_spell("Kamehameha", 6))
    except Exception as e:
        print(e)
