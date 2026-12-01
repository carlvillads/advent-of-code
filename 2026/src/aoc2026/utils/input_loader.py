from pathlib import Path

_INPUTS_DIR = Path(__file__).resolve().parent.parent.parent.parent.joinpath("inputs")
print(_INPUTS_DIR)

def read_input(day: int) -> list[str]:
    input_file = _INPUTS_DIR.glob(f"*{day}.txt")
    input_file = str(next(input_file))
    lines = []
    with open(str(input_file)) as f:
        for line in f:
            lines.append(line.rstrip())

    return lines

if __name__ == "__main__":
    read_input(1)
