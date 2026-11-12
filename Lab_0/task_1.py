fio = input("Введите фамили имя и отчество: ")

#if (fio.isalpha())
if len(fio.split()) == 3: 
    surname, name, patronymic = fio.split()
    surname = surname.capitalize()
    name = name[0].upper()
    patronymic = patronymic[0].upper()
    print(f"{surname} {name}. {patronymic}.")
else: 
    print("Введите фамилию име и отчество через пробелы")
