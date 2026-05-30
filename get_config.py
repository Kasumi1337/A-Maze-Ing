import random
from typing import Any


def check_all(input_dict: dict[str, Any]) -> None:
    necessary_list = ["width", "height", "entry", "exit", "perfect"]

    for n in necessary_list:
        if n not in input_dict:
            raise ValueError(
                f"FormatError: There is not all necessary "
                f"value : {necessary_list}"
            )


def check_config(input_dict: dict[str, Any]) -> None:
    width = int(input_dict["width"])
    height = int(input_dict["height"])
    entry_x = int(input_dict["entry"][0])
    entry_y = int(input_dict["entry"][1])
    exit_x = int(input_dict["exit"][0])
    exit_y = int(input_dict["exit"][1])
    if "seed" in input_dict:
        seed = int(input_dict["seed"])
        if seed < 0:
            raise ValueError(
                "ValueError: Seed must be between 0 and 1 000 000."
            )

    if width < 2:
        raise ValueError("ValueError: Width should be greater than 2.")
    if width > 70:
        raise ValueError("ValueError: Width should be less than 70.")

    if height < 2:
        raise ValueError("ValueError: Height should be greater than 2.")
    if height > 70:
        raise ValueError("ValueError: Height should be less than 70.")

    if (entry_x, entry_y) == (exit_x, exit_y):
        raise ValueError(
            "ValueError: Entry and exit can't be at same "
            "coordinate, pls change one of them."
        )

    if entry_x >= width:
        raise ValueError(
            "ValueError: First number of your entry should be "
            "less than width"
        )

    if entry_y >= height:
        raise ValueError(
            "ValueError: Second number of your entry should be "
            "less than height"
        )

    if exit_x >= width:
        raise ValueError(
            "ValueError: First number of your exit should be "
            "less than width"
        )

    if exit_y >= height:
        raise ValueError(
            "ValueError: Second number of your exit should be "
            "less than height"
        )

    if entry_x < 0 or entry_x >= width:
        raise ValueError("ValueError: Entry X must be over 0.")

    if entry_y < 0 or entry_y >= height:
        raise ValueError("ValueError: Entry Y must be over 0.")

    if exit_x < 0 or exit_x >= width:
        raise ValueError("ValueError: Exit X must be over 0.")

    if exit_y < 0 or exit_y >= height:
        raise ValueError("ValueError: Exit Y must be over 0.")


def get_config(textfile: str) -> dict[str, Any]:
    with open(textfile, "r") as config:
        input_dict: dict[str, Any] = {}
        try:
            for line in config:
                line = line.strip()
                if line.startswith("#"):
                    continue
                try:
                    key, value = line.split("=", 1)
                except ValueError:
                    if line == "":
                        raise ValueError(
                            "FormatError: Empty line are not "
                            "allowed in the config file."
                        )
                    else:
                        raise ValueError(
                            "FormatError: You may have strictly "
                            "one '=' after keyword"
                        )

                if key in ["WIDTH", "HEIGHT"]:
                    if value.isdigit():
                        input_dict[key.lower()] = int(value)
                    else:
                        raise ValueError(
                            "FormatError: Wrong value in the "
                            "configuration file, please make sur "
                            "you it's a int."
                        )

                elif key == "SEED":
                    if value == "":
                        x = random.randint(0, 100000)
                        input_dict[key.lower()] = int(x)
                    elif value.isdigit():
                        input_dict[key.lower()] = int(value)
                    else:
                        raise ValueError(
                            "FormatError: Wrong value in the "
                            "configuration file, please make sur "
                            "you it's a int."
                        )

                elif key in ["ENTRY", "EXIT"]:
                    if "," in value:
                        try:
                            t = tuple(map(int, value.split(",")))
                            input_dict[key.lower()] = t
                        except Exception:
                            raise Exception(
                                "FormatError: ENTRY/EXIT should be a int"
                            )
                    else:
                        raise ValueError(
                            "FormatError: Wrong value: check the "
                            "way you type the tuple, you have to "
                            "put 2 int separeted by a ','."
                        )

                elif key == "OUTPUT_FILE":
                    if value.endswith(".txt"):
                        input_dict[key.lower()] = value
                    else:
                        raise ValueError(
                            "FormatError: Wrong file output, "
                            "may be sure it's end with '.txt'"
                        )

                elif key == "PERFECT":
                    if value == "true":
                        input_dict[key.lower()] = True
                    elif value == "false":
                        input_dict[key.lower()] = False
                    else:
                        raise ValueError(
                            "FormatError: Wrong value, you have "
                            "to return 'true' or 'false', may sure "
                            "it's lowercase."
                        )

                else:
                    raise ValueError("FormatError: Unknown key in config file")

        except (ValueError, TypeError, FileNotFoundError):
            raise
    try:
        check_all(input_dict)
        check_config(input_dict)
    except ValueError as err:
        raise ValueError(err)
    return input_dict
