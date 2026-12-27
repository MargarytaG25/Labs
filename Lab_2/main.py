
import sys
from stats import StationStats
def process_file(file_path: str) -> dict[str, StationStats]:
    stats: dict[str, StationStats] = {}

    try:
        with open(file_path, "r", encoding="utf-8") as file:
            for line in file:
                station, sep, temp_str = line.partition(";")
                if not sep:
                    continue

                temp = float(temp_str)

                record = stats.get(station)
                if record is None:
                    record = StationStats()
                    stats[station] = record
                record.update(temp)
    except OSError as e:
        print(f"Ошибка при чтении файла '{file_path}': {e}", file=sys.stderr)
        sys.exit(1)

    return stats



def main() -> None:
    if len(sys.argv) < 2 or len(sys.argv) > 3:
        print("Ошибка: неверное количество аргументов. Пожалуйста, напишитте в виде: python main.py входной_файл выходной_файл", file=sys.stderr)#исправить принт для пользователя ясный
        sys.exit(1)

    file_path = sys.argv[1]
    output_path = sys.argv[2] if len(sys.argv) == 3 else None

    stats = process_file(file_path)
    results: list[str] = []

    for station in sorted(stats.keys()):
        results.append(f"{station};{stats[station]}")


    if output_path:
        try:
            with open(output_path, "w", encoding="utf-8") as f:
                for res in results:
                    print(res, file=f)#функция которая докидывет \n сама
        except OSError as e:
            print(f"Ошибка при записи файла '{output_path}': {e}", file=sys.stderr)
            sys.exit(1)
    else:
        for res in results:
            print(res)

if __name__ == "__main__":
    main()
