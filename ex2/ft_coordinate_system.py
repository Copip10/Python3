import math


def get_player_pos() -> tuple[float, float, float]:
    while True:
        inp_string = input(
            "Enter new coordinates as floats in format 'x,y,z': ")
        try:
            x, y, z = (i for i in inp_string.split(","))
        except ValueError:
            print("Invalid syntax")
            continue
        try:
            fx, fy, fz = float(x), float(y), float(z)
            return (fx, fy, fz)
        except ValueError as e:
            print(f"Error on parameter: {e}")


def main() -> None:
    print("=== Game Coordinate System ===")

    first = get_player_pos()
    print(f"Got a first tuple: {(first[0], first[1], first[2])}")
    print(f"It includes: X={first[0]}, Y={first[1]}, Z={first[2]}")
    dis = round(math.sqrt((0 - first[0])**2
                          + (0 - first[1])**2
                          + (0 - first[2])**2), 4)
    print(f"Distance to center: {dis}\n")
    second = get_player_pos()
    dis = round(math.sqrt((first[0] - second[0])**2
                          + (first[1] - second[1])**2
                          + (first[2] - second[2])**2), 4)
    print(f"Distance between the 2 sets of coordinates: {dis}")


if __name__ == "__main__":
    main()
