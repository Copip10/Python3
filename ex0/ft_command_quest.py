import sys


def main() -> None:
    ac = len(sys.argv)
    av = sys.argv
    i = 1
    print("=== Command Quest ===")
    print(f"Program name: {av[0]}")
    if ac == 1:
        print("No arguments provided!")
    else:
        print(f"Arguments received: {ac - 1}")
        while i < ac:
            print(f"Argument {i}: {av[i]}")
            i += 1
    print(f"Total arguments: {ac}")


if __name__ == "__main__":
    main()
