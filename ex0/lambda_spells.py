from typing import Any

relics = [
    {"name": "Obsidian Ring", "power": 64, "type": "accessory"},
    {"name": "Storm Lance", "power": 103, "type": "weapon"},
    {"name": "Emerald Tome", "power": 77, "type": "focus"},
    {"name": "Bone Talisman", "power": 91, "type": "accessory"},
]

apprentices = [
    {"name": "Kael", "power": 58, "element": "water"},
    {"name": "Mira", "power": 101, "element": "fire"},
    {"name": "Tobin", "power": 74, "element": "stone"},
    {"name": "Yuna", "power": 88, "element": "wind"},
    {"name": "Bram", "power": 99, "element": "void"},
]

incantations = ["silence", "gust", "mirage", "frostbite"]


def artifact_sorter(
        artifacts: list[dict[str, Any]]) -> list[dict[str, Any]]:
    return sorted(artifacts, key=lambda item: item["power"], reverse=True)


def power_filter(
        mages: list[dict[str, Any]], min_power: int) -> list[dict[str, Any]]:
    return list(filter(lambda m: m["power"] >= min_power, mages))


def spell_transformer(spells: list[str]) -> list[str]:
    return list(map(lambda s: f"~ {s} ~", spells))


def mage_stats(mages: list[dict[str, Any]]) -> dict[str, Any]:
    strongest = max(mages, key=lambda m: m["power"])
    weakest = min(mages, key=lambda m: m["power"])
    total = sum(map(lambda m: m["power"], mages))
    return {
        "max_power": strongest["power"],
        "min_power": weakest["power"],
        "avg_power": round(total / len(mages), 2),
    }


if __name__ == "__main__":
    print("Testing artifact sorter...")
    try:
        ranked = artifact_sorter(relics)
        print(f"{ranked[0]['name']} ({ranked[0]['power']} power) leads "
              f"over {ranked[1]['name']} ({ranked[1]['power']} power)")
    except Exception as error:
        print(error)

    print("\nTesting power filter...")
    try:
        print(power_filter(apprentices, 85))
    except Exception as error:
        print(error)

    print("\nTesting spell transformer...")
    try:
        print(spell_transformer(incantations))
    except Exception as error:
        print(error)

    print("\nTesting mage stats...")
    try:
        print(mage_stats(apprentices))
    except Exception as error:
        print(error)
