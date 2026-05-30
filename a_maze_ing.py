from get_config import get_config
import random
from mazegen.mazegen import MazeGenerator
import os
import sys
from typing import Any

re_gen = False


def main_gen(color: str) -> None:
    try:
        gen, path = create_maze()
        display_maze(gen, color, path, False)
    except Exception as err:
        print(err)


def create_maze() -> tuple[MazeGenerator, list[str]]:
    global re_gen
    info: dict[str, Any] = {}
    try:
        info = get_config(sys.argv[1])
    except Exception as err:
        print(err)

    if info["entry"][0] > info["width"]:
        print("error")
    elif info["entry"][1] > info["height"]:
        print("error")
    elif info["exit"][0] > info["width"]:
        print("error")
    elif info["exit"][1] > info["height"]:
        print("error")

    seed: int
    try:
        seed = info["seed"]
    except Exception:
        seed = random.randint(0, 100000)
        # seed = str(i)
        # with open("config.txt", "a") as conf_file:
        #     conf_file.write("\nSEED=" + seed)
    if re_gen is True:
        seed = random.randint(0, 100000)
    gen = MazeGenerator(
        info["width"], info["height"], info["entry"],
        info["exit"], seed, info["perfect"],
    )
    try:
        gen.generate()
        path = gen.solve()
    except (ValueError, FileNotFoundError, TypeError):
        raise
    with open(info["output_file"], "w") as file:
        for line in gen.to_hex():
            file.write(line + "\n")
        entry = info["entry"]
        exite = info["exit"]
        file.write(f'\n{entry[0]},{entry[1]} \n')
        file.write(f'{exite[0]},{exite[1]} \n')
        file.write("".join(gen.solve()))
    re_gen = True
    return gen, path


def display_maze(
    gen: MazeGenerator,
    color: str,
    path: list[str],
    show_path: bool,
) -> None:
    COLOR_IN = "\033[32m"   # Vert
    COLOR_OUT = "\033[31m"  # Rouge
    COLOR_GRAY = "\033[90m"  # Gris foncé
    RESET = "\033[0m"
    count = 0
    path_cells: set[tuple[int, int]] = set()
    px, py = gen.entry
    path_cells.add((px, py))
    for letter in path:
        if letter == "N":
            py -= 1
        elif letter == "S":
            py += 1
        elif letter == "E":
            px += 1
        elif letter == "W":
            px -= 1
        path_cells.add((px, py))

    for y in range(gen.height):
        count += 1
        row_top = ""
        row_mid = ""
        for x in range(gen.width):
            cell = gen.grid[y][x]
            is_entry = (x, y) == gen.entry
            is_exit = (x, y) == gen.exit_pos
            is_full_block = (cell == 0xF)
            if count == 1 or (cell & 0b0001):
                row_top += color + "███" + RESET
            else:
                row_top += color + "█" + RESET + "  "
            if x == 0 or (cell & 0b1000):
                row_mid += color + "█" + RESET
            else:
                row_mid += " "
            if is_entry:
                row_mid += COLOR_IN + "██" + RESET
            elif is_exit:
                row_mid += COLOR_OUT + "██" + RESET
            elif is_full_block:
                row_mid += COLOR_GRAY + "██" + RESET
            elif show_path and (x, y) in path_cells:
                row_mid += "\033[0m🯅 "
            else:
                row_mid += "  "
        print(row_top + color + "█" + RESET)
        print(row_mid + color + "█" + RESET)
    print(color + "█" * (gen.width * 3 + 1) + RESET)


def menu_main(i: int, seed: str) -> None:
    info = get_config(sys.argv[1])
    color = ["\033[0m", "\033[91m", "\033[92m", "\033[94m", "\033[93m",
             "\033[95m", "\033[96m", "\033[98;5;45m"]
    try:
        gen, path = create_maze()
        show_path = False
    except Exception as err:
        print(err)
        return
    while True:
        width = int(info["width"])
        entry = info["entry"]
        exit_pos = info["exit"]
        perfect = info["perfect"]
        height = info["height"]
        print(color[0])
        print("     HotKeys :")
        print("         C - Rotate maze colors")
        print("         ENTER - Re-generate a new maze")
        print("         E - Show/Hide path from entry to exit")
        print("         Q - Quit")
        print("")
        print(
            f"          Entry: {entry} | Exit {exit_pos} | "
            f"Perfect: {perfect}"
        )
        print(f"                     Width: {width} | Height: {height}\n")
        if width < 7 or height < 7:
            print("    Size too short for 42 pattern.")
        key = input("> ")

        if key == "q" or key == "Q":
            exit()

        elif key == "c" or key == "C":
            os.system("clear")
            if i == len(color) - 1:
                i = 0
            else:
                i += 1
            display_maze(gen, color[i], path, show_path)

        elif key == "e" or key == "E":
            os.system("clear")
            show_path = not show_path
            display_maze(gen, color[i], path, show_path)

        elif key == "":
            os.system("clear")
            # x = random.randint(0, 100000)
            # seed = str(x)
            # with open("config.txt", "r+") as f:
            #     d = f.readlines()
            #     f.seek(0)
            #     for j in d[:-1]:
            #         f.write(j)
            #     f.truncate()
            #     f.write("SEED=" + str(seed))
            try:
                gen, path = create_maze()
                display_maze(gen, color[i], path, show_path)
            except Exception as err:
                print(err)
        else:
            os.system("clear")
            display_maze(gen, color[i], path, show_path)


def input_check() -> None:
    if len(sys.argv) > 2:
        print("InputError: Too many arguments please follow this example :")
        print("python3 a_maze_ing.py 'text.txt'")
        quit()
    if len(sys.argv) < 2:
        print("InputError: Not enough arguments please follow this example :")
        print("python3 a_maze_ing.py 'text.txt'")
        quit()
    try:
        if sys.argv[1].endswith(".txt"):
            get_config(sys.argv[1])
        else:
            raise ValueError("InputError: the file type must be '.txt'")
    except Exception as err:
        err_str = str(err)
        if f"{sys.argv[1]}" in err_str:
            err_str = err_str.split("'")[1]
            print(
                f"FileNotFoundError: {err_str} is not in the file, please "
                f"make sur you type the right name."
            )
        else:
            print(err_str)
        quit()


if __name__ == "__main__":
    input_check()
    color = ["\033[0m", "\033[91m", "\033[92m", "\033[94m", "\033[93m",
             "\033[95m", "\033[96m", "\033[98;5;45m"]
    textefile = sys.argv[1]
    try:
        info = get_config(textefile)
        os.system("clear")
        gen, path = create_maze()
        i = 0
        display_maze(gen, color[i], path, show_path=False)
        menu_main(i, str(gen.seed))
    except (ValueError, FileNotFoundError, TypeError, Exception) as err:
        print(err)
