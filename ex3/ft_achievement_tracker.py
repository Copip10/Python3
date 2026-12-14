import random

class Player():
    def __init__(self, name: str, achievements: set) -> None:
        self.name = name
        self.achievements = achievements

def gen_player_achievements(all_achievements: list) -> set:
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

    print("=== Achievement Tracker System ===\n")

    alice = Player("Alice", gen_player_achievements(all_achievements))
    bob = Player("Bob", gen_player_achievements(all_achievements))
    charlie = Player("Charlie", gen_player_achievements(all_achievements))
    dylan = Player("Dylan", gen_player_achievements(all_achievements))

    print(f"Player {alice.name}: {alice.achievements}\n")
    print(f"Player {bob.name}: {bob.achievements}\n")
    print(f"Player {charlie.name}: {charlie.achievements}\n")
    print(f"Player {dylan.name}: {dylan.achievements}\n")

    print(f"All distinct achievements: {set(all_achievements)}\n")

    same_achievements = alice.achievements & bob.achievements & charlie.achievements & dylan.achievements
    print(f"Common achievements: {same_achievements}\n")
    print(f"Only {alice.name} has: {alice.achievements - (bob.achievements | charlie.achievements | dylan.achievements)}")
    print(f"Only {bob.name} has: {bob.achievements - (alice.achievements | charlie.achievements | dylan.achievements)}")
    print(f"Only {charlie.name} has: {charlie.achievements - (alice.achievements | bob.achievements | dylan.achievements)}")
    print(f"Only {dylan.name} has: {dylan.achievements - (alice.achievements | charlie.achievements | bob.achievements)}\n")


    print(f"{alice.name} is missing: {set(all_achievements) - alice.achievements}\n")
    print(f"{bob.name} is missing: {set(all_achievements) - bob.achievements}\n")
    print(f"{charlie.name} is missing: {set(all_achievements) - charlie.achievements}\n")
    print(f"{dylan.name} is missing: {set(all_achievements) - dylan.achievements}\n")


if __name__ == "__main__":
    main()