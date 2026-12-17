import random


class Player():
    def __init__(self, name: str, achievements: set[str]) -> None:
        self.name = name
        self.achievements = achievements


def gen_player_achievements(all_achievements: list[str]) -> set[str]:
    randamount = random.randint(1, len(all_achievements))
    return set(random.sample(all_achievements, randamount))


def main() -> None:

    all_achievements = [
        'Crafting Genius',
        'World Savior',
        'Master Explorer',
        'Collector Supreme',
        'Untouchable',
        'Boss Slayer',
        'Strategist',
        'Unstoppable',
        'Speed Runner',
        'Survivor',
        'Treasure Hunter',
        'First Steps',
        'Sharp Mind']
    all_set = set(all_achievements)

    print("=== Achievement Tracker System ===\n")

    alice = Player("Alice", gen_player_achievements(all_achievements))
    bob = Player("Bob", gen_player_achievements(all_achievements))
    charlie = Player("Charlie", gen_player_achievements(all_achievements))
    dylan = Player("Dylan", gen_player_achievements(all_achievements))

    print(f"Player {alice.name}: {alice.achievements}\n")
    print(f"Player {bob.name}: {bob.achievements}\n")
    print(f"Player {charlie.name}: {charlie.achievements}\n")
    print(f"Player {dylan.name}: {dylan.achievements}\n")

    all_distinct = alice.achievements.union(
        bob.achievements, charlie.achievements, dylan.achievements)
    print(f"All distinct achievements: {all_distinct}\n")

    same_achievements = alice.achievements.intersection(
        bob.achievements, charlie.achievements, dylan.achievements)
    print(f"Common achievements: {same_achievements}\n")

    only_alice = alice.achievements.difference(
        bob.achievements.union(charlie.achievements, dylan.achievements))
    only_bob = bob.achievements.difference(
        alice.achievements.union(charlie.achievements, dylan.achievements))
    only_charlie = charlie.achievements.difference(
        alice.achievements.union(bob.achievements, dylan.achievements))
    only_dylan = dylan.achievements.difference(
        alice.achievements.union(charlie.achievements, bob.achievements))
    print(f"Only {alice.name} has: {only_alice}")
    print(f"Only {bob.name} has: {only_bob}")
    print(f"Only {charlie.name} has: {only_charlie}")
    print(f"Only {dylan.name} has: {only_dylan}\n")

    alice_missing = all_set.difference(alice.achievements)
    bob_missing = all_set.difference(bob.achievements)
    charlie_missing = all_set.difference(charlie.achievements)
    dylan_missing = all_set.difference(dylan.achievements)
    print(f"{alice.name} is missing: {alice_missing}\n")
    print(f"{bob.name} is missing: {bob_missing}\n")
    print(f"{charlie.name} is missing: {charlie_missing}\n")
    print(f"{dylan.name} is missing: {dylan_missing}\n")


if __name__ == "__main__":
    main()
