import math
import sys


def round_half_up(value: float) -> float:
    return math.floor(value * 10.0 + 0.5) / 10.0


def process_file(file_path: str) -> dict[str, list[float | int]]:
    stats: dict[str, list[float | int]] = {}

    try:
        with open(file_path, "r", encoding="utf-8") as file:
            for line in file:
                line = line.rstrip("\n")
                if not line:
                    continue

                station, temp_str = line.rsplit(";", 1)
                temp = float(temp_str)

                if station not in stats:
                    stats[station] = [temp, temp, temp, 1]
                else:
                    record = stats[station]
                    if temp < record[0]:
                        record[0] = temp
                    if temp > record[1]:
                        record[1] = temp
                    record[2] += temp
                    record[3] += 1
    except OSError as e:
        print(f"Ошибка при чтении файла '{file_path}': {e}", file=sys.stderr)
        sys.exit(1)

    return stats


def main() -> None:
    if len(sys.argv) < 2 or len(sys.argv) > 3:
        print("Ошибка: неверное количество аргументов.", file=sys.stderr)
        sys.exit(1)

    file_path = sys.argv[1]
    output_path = sys.argv[2] if len(sys.argv) == 3 else None

    stats = process_file(file_path)
    results: list[str] = []

    for station in sorted(stats.keys()):
        min_temp, max_temp, total_temp, count = stats[station]
        mean_temp = round_half_up(total_temp / count)
        results.append(f"{station};{min_temp:.1f};{mean_temp:.1f};{max_temp:.1f}")

    if output_path:
        try:
            with open(output_path, "w", encoding="utf-8") as f:
                for res in results:
                    f.write(res + "\n")
        except OSError as e:
            print(f"Ошибка при записи файла '{output_path}': {e}", file=sys.stderr)
            sys.exit(1)
    else:
        for res in results:
            print(res)

if __name__ == "__main__":
    main()
