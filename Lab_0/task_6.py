print ("Напишите дату типа 11.11")
data = input()
day, month = data.split('.')
day = int(day)
month = int(month)
if month < 1 or month > 12 : print ("Введена не корректная дата")
elif month == 1 : 
    if day < 1 or day > 31: print ("Введена не корректная дата")
    elif day <=20 : print ("Козерог")
    elif day >=21 : print ("Водолей")
elif month == 2 : 
    if day < 1 or day > 29: print ("Введена не корректная дата")
    elif day <=19 : print ("Водолей")
    elif day >=20 : print ("Рыбы")
elif month == 3 : 
    if day < 1 or day > 31: print ("Введена не корректная дата")
    elif day <=20 : print ("Рыбы")
    elif day >=21 : print ("Овен")
elif month == 4 : 
    if day < 1 or day > 30: print ("Введена не корректная дата")
    elif day <=20 : print ("Овен")
    elif day >=21 : print ("Телец")
elif month == 5 : 
    if day < 1 or day > 31: print ("Введена не корректная дата")
    elif day <=20 : print ("Телец")
    elif day >=21 : print ("Близнецы")
elif month == 6 : 
    if day < 1 or day > 30: print ("Введена не корректная дата")
    elif day <=21 : print ("Близнецы")
    elif day >=22 : print ("Рак")
elif month == 7 : 
    if day <1 or day > 31: print ("Введена не корректная дата")
    elif day <=22 : print ("Рак")
    elif day >=23 : print ("Лев")
elif month == 8 : 
    if day <1 or day > 30: print ("Введена не корректная дата")
    elif day <=21 : print ("Лев")
    elif day >=22 : print ("Дева")
elif month == 9 : 
    if day <1 or day > 30: print ("Введена не корректная дата")
    elif day <=23 : print ("Дева")
    elif day >=24 : print ("Весы")
elif month == 10 : 
    if day <1 or day > 31: print ("Введена не корректная дата")
    elif day <=23 : print ("Весы")
    elif day >=24 : print ("Скорпион")
elif month == 11 : 
    if day <1 or day > 30: print ("Введена не корректная дата")
    elif day <=22 : print ("Скорпион")
    elif day >=23 : print ("Стрелец")
elif month == 12 : 
    if day <1 or day > 31: print ("Введена не корректная дата")
    elif day <=22 : print ("Стрелец")
    elif day >=23 : print ("Козерог")
