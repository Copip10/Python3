import sys



def main() -> None:
    ac = len(sys.argv)
    av = sys.argv
    i = 0
    print("=== Command Quest ===")
    print(f"Program name: {av[0]}")
    if ac == 1:
        print("No arguments provided!")
    else:
        print(f"Arguments reiceved: {ac - 1}")
        for i in range(1, ac):
            print(f"Argument {i}: {av[i]}")
    print(f"Total arguments: {ac}")


if __name__ == "__main__":
    main()