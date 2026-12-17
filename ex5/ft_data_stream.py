import random
from typing import Generator


def gen_event() -> Generator[tuple[str, str], None, None]:
    list_name = ["Alice", "Bob", "Charlie", "David", "Eve"]
    list_action = ["jump", "run", "shoot", "hide", "dance"]
    while True:
        player = random.choice(list_name)
        action = random.choice(list_action)
        yield (player, action)


def consume_event(
    events: list[tuple[str, str]],
) -> Generator[tuple[str, str], None, None]:
    while len(events) > 0:
        index = random.randint(0, len(events) - 1)
        event = events[index]
        del events[index]
        yield event


def main() -> None:
    print("=== Game Data Stream Processor ===")
    first = gen_event()

    for i in range(1000):
        event = next(first)
        print(f"Event {i}: Player {event[0]} did action {event[1]}")

    list_ten = [next(first) for _ in range(10)]
    print(f"Built list of 10 events: {list_ten}")

    for event in consume_event(list_ten):
        print(f"Got event from list: {event}")
        print(f"Remains in list: {list_ten}")


if __name__ == "__main__":
    main()
