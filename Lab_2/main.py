import sys
from stats import StationStats

CHUNK_SIZE = 16 * 1024 * 1024  # 16 МБ

def process_file(file_path: str) -> dict[bytes, StationStats]:
    stats: dict[bytes, StationStats] = {}
    get_stat = stats.get

    try:
        with open(file_path, "rb") as file:
            tail = b""
            while True:
                chunk = file.read(CHUNK_SIZE)
                if not chunk:
                    break

                data = tail + chunk
                last_newline = data.rfind(b"\n")
                if last_newline == -1:
                    tail = data
                    continue

                lines = data[:last_newline].splitlines()
                tail = data[last_newline + 1 :]

                for line in lines:
                    station, sep, temp_bytes = line.partition(b";")
                    if not sep:
                        continue

                    record = get_stat(station)
                    if record is None:
                        record = StationStats()
                        stats[station] = record
                    record.update(float(temp_bytes))
    except OSError as e:
        print(f"Ошибка при чтении файла '{file_path}': {e}", file=sys.stderr)
        sys.exit(1)

    return stats

def main() -> None:
    if len(sys.argv) < 2 or len(sys.argv) > 3:
        print(
            "Ошибка: неверное количество аргументов. Пожалуйста, напишите в виде: python main.py входной_файл [выходной_файл]",
            file=sys.stderr,
        )
        sys.exit(1)

    file_path = sys.argv[1]
    output_path = sys.argv[2] if len(sys.argv) == 3 else None

    raw_stats = process_file(file_path)
    decoded_stats = {}
    for k, v in raw_stats.items():
        decoded_stats[k.decode("utf-8")] = v
    results: list[str] = []
    for station in sorted(decoded_stats.keys()):
        results.append(f"{station};{decoded_stats[station]}")

    if output_path:
        try:
            with open(output_path, "w", encoding="utf-8") as f:
                for res in results:
                    print(res, file=f)
        except OSError as e:
            print(f"Ошибка при записи файла '{output_path}': {e}", file=sys.stderr)
            sys.exit(1)
    else:
        for res in results:
            print(res)


if __name__ == "__main__":
    main()
