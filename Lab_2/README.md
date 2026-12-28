Команды для запуска и проверки:
• Запуск: uv run main.py data/measurements_1k.txt out.txt
• Проверка: uv run python data/check.py data/output_1k.txt out.txt
• Профилирование: uv run python -m cProfile -s tottime main.py data/measurements_1m.txt out.txt
• Построчное профилирование: $env:LINE_PROFILE="1"; uv run main.py data/measurements_1m.txt out.txt
• Замер времени: (Measure-Command { uv run main.py data/measurements_10m.txt out.txt }).TotalSeconds

Профилирование (cProfile) на 1 млн строк

         3000181 function calls (3000177 primitive calls) in 1.233 seconds

   Ordered by: internal time

   ncalls  tottime  percall  cumtime  percall filename:lineno(function)
        1    0.802    0.802    1.214    1.214 main.py:3(process_file)
  1000000    0.152    0.000    0.152    0.000 {method 'rsplit' of 'str' objects}
  1000000    0.131    0.000    0.131    0.000 stats.py:10(update)
  1000017    0.130    0.000    0.130    0.000 {method 'rstrip' of 'str' objects}

Построчное профилирование (line_profiler)

Total time: 2.73 s
Function: process_file at line 7

Line #      Hits         Time  Per Hit   % Time  Line Contents
==============================================================
    29   1000001    2099226.0      2.1      7.7  for line in lines:
    30   1000000    3032731.0      3.0     11.1      station, sep, temp_bytes = line.partition(b";")
    31   1000000    2137018.0      2.1      7.8      if not sep:
    34   1000000    2698948.0      2.7      9.9      record = get_stat(station)
    35   1000000    2051011.0      2.1      7.5      if record is None:
    38   1000000   14458542.0     14.5     52.9      record.update(float(temp_bytes))


Замеры времени по версиям

- v1 (базовая с классом StationStats, rsplit + rstrip): 10 млн строк — 4.58 с, 100 млн строк — 44.55 с
- v2 (убрала rstrip, заменила rsplit на partition, добавила __slots__): 10 млн строк — 3.42 с, 100 млн строк — 33.56 с
- v3 (бинарное чтение rb, вынесла stats.get из цикла, decode только при выводе): 10 млн строк — 3.44 с, 100 млн строк — 33.43 с
- v4 (чтение кусками по 16 МБ через read + splitlines): 10 млн строк — 3.73 с, 100 млн строк — 35.98 с
