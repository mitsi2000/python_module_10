from typing import Any


artifacts = [{'name': 'Water Chalice', 'power': 81, 'type': 'accessory'},
             {'name': 'Fire Staff', 'power': 85, 'type': 'armor'},
             {'name': 'Shadow Blade', 'power': 116, 'type': 'accessory'},
             {'name': 'Ice Wand', 'power': 70, 'type': 'focus'}]

mages = [{'name': 'Phoenix', 'power': 98, 'element': 'earth'},
         {'name': 'Rowan', 'power': 72, 'element': 'wind'},
         {'name': 'Riley', 'power': 93, 'element': 'light'},
         {'name': 'Zara', 'power': 95, 'element': 'wind'},
         {'name': 'Sage', 'power': 96, 'element': 'lightning'}]

spells = ['darkness', 'tornado', 'earthquake', 'flash']


def artifact_sorter(
        artifacts: list[dict[str, Any]]
        ) -> list[dict[str, Any]]:
    return sorted(
        artifacts,
        key=lambda artifact: artifact["power"],
        reverse=True)


def power_filter(
        mages: list[dict[str, Any]],
        min_power: int
        ) -> list[dict[str, Any]]:
    return list(filter(
            lambda mage: mage["power"] >= min_power,
            mages
            ))


def spell_transformer(spells: list[str]) -> list[str]:
    return list(map(
            lambda spell: f"* {spell} *",
            spells
            ))


def mage_stats(mages: list[dict[str, Any]]) -> dict[str, Any]:
    maximum = max(mages, key=lambda mage: mage["power"])["power"]
    minimum = min(mages, key=lambda mage: mage["power"])["power"]
    average = round(sum([mage['power'] for mage in mages]) / len(mages), 2)
    return {
            "max_power": maximum,
            "min_power": minimum,
            "average": average
            }


if __name__ == "__main__":
    print("Testing artifact sorter...")
    try:
        print(artifact_sorter(artifacts))
    except Exception as e:
        print(e)

    print("\nTesting power filter...")
    try:
        print(power_filter(mages, 95))
    except Exception as e:
        print(e)

    print("\nTesting spell transformer...")
    try:
        print(spell_transformer(spells))
    except Exception as e:
        print(e)

    print("\nTesting mage stats...")
    try:
        print(mage_stats(mages))
    except Exception as e:
        print(e)
