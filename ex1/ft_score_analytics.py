import sys


def main() -> None:
    ac = len(sys.argv)
    av = sys.argv
    i = 0
    final_score_list = []
    print("=== Player Score Analytics ===")

    if ac != 1:
        for i in range(1, ac):
            try:
                final_score_list += [int(av[i])]
            except ValueError:
                print(f"Invalid parameter: '{av[i]}'")

    if len(final_score_list) != 0:
        print(f"Scores processed: {final_score_list}")
        print(f"Total players: {len(final_score_list)}")
        print(f"Total score: {sum(final_score_list)}")
        print(f"Average score: {sum(final_score_list)/len(final_score_list)}")
        print(f"High score: {max(final_score_list)}")
        print(f"Low score: {min(final_score_list)}")
        print(f"Score range: {max(final_score_list) - min(final_score_list)}")

    else:

        print("No scores provided, Usage: python3 ft_score_analytics.py "
              "<score1> <score2> ...")


if __name__ == "__main__":
    main()
