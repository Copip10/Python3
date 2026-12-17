import random


def ft_data_alchemist() -> None:
    print("=== Game Data Alchemist ===")

    list_names = ["Alice", "bob", "Coralie", "david", "eve", "Annie"]
    print(f"Original list: {list_names}")
    new_list_all_cap = [name.capitalize() for name in list_names]

    print(f"All names capitalized: {new_list_all_cap}")
    new_list_cap_first = [name for name in list_names if name[0].isupper()]
    print(f"All names capitalized first letter: {new_list_cap_first}")

    new_dict_name_score = {
        name: random.randint(0, 100)
        for name in new_list_all_cap
    }
    print(f"Dictionary of names and random scores: {new_dict_name_score}")
    average = sum(new_dict_name_score.values()) / len(new_dict_name_score)
    print(f"Average score: {round(average, 1)}")

    new_dict_higher_score = {
        name: score
        for name, score in new_dict_name_score.items()
        if score > average
    }
    print(
        "Dictionary of names with scores higher than average: "
        f"{new_dict_higher_score}")


if __name__ == "__main__":
    ft_data_alchemist()
