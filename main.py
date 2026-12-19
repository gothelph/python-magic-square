import argparse


def is_magic_square(rows: list[list[int]]) -> bool:
    size = len(rows)
    if not size or any(len(row) != size for row in rows):
        return False

    values = {value for row in rows for value in row}
    if values != set(range(1, size * size + 1)):
        return False

    target = size * (size * size + 1) // 2
    return (
        all(sum(row) == target for row in rows)
        and all(sum(column) == target for column in zip(*rows))
        and sum(rows[index][index] for index in range(size)) == target
        and sum(rows[index][size - 1 - index] for index in range(size)) == target
    )


def parse_row(value: str) -> list[int]:
    try:
        return [int(item.strip()) for item in value.split(",")]
    except ValueError as error:
        raise argparse.ArgumentTypeError("Укажите целые числа через запятую.") from error


def main() -> int:
    parser = argparse.ArgumentParser(description="Проверка нормального магического квадрата.")
    parser.add_argument("rows", nargs="+", type=parse_row, metavar="СТРОКА")
    args = parser.parse_args()
    if not is_magic_square(args.rows):
        print("Это не нормальный магический квадрат.")
        return 1

    print(f"Магический квадрат. Сумма каждой линии: {sum(args.rows[0])}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
