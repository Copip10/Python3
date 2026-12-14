import sys


def check_input(av: list[str]) -> dict[str, int]:
    final_dict = dict()
    for word in av:
        subwords = word.split(":")
        if len(subwords) != 2:
            print(f"Error - invalid parameter '{subwords[0]}'")
        else:
            try:
                test = int(subwords[1])
                if test <= 0:
                    print(f"Quantity error for {subwords[0]}: "
                          f"quantity must be greater than 0")
                elif subwords[0] in final_dict:
                    print(f"Redundant item '{subwords[0]}' - discarding")
                else:
                    final_dict[subwords[0]] = test
            except ValueError as e:
                print(f"Quantity error for {subwords[0]}: {e}")

    return final_dict


def ft_inventory_system() -> None:
    av = sys.argv
    final_dict = check_input(av[1:])
    if len(final_dict) == 0:
        print("No valid items provided")
        return
    print(f"Got inventory: {final_dict}")
    print(f"Item list: {[x for x in final_dict.keys()]}")
    total = sum(final_dict.values())
    print(f"Total quantity of the {sum(1 for x in final_dict.keys())} "
          f"items: {total}")
    max_item = list(final_dict)[0]
    min_item = list(final_dict)[0]
    for x in final_dict:
        print(f"Item {x} represents {round(final_dict[x]/total*100, 1)}%")
        if final_dict[x] > final_dict[max_item]:
            max_item = x
        if final_dict[x] < final_dict[min_item]:
            min_item = x
    print(f"Item most abundant: {max_item} "
          f"with quantity {final_dict[max_item]}")
    print(f"Item least abundant: {min_item} "
          f"with quantity {final_dict[min_item]}")

    final_dict.update({'magic_item': 1})
    print(f"Update inventory: {final_dict}")


if __name__ == "__main__":
    ft_inventory_system()
