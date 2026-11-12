import random
num = random.randint(1, 100)
print("Число загадано. Введите Ваше число: ")
num_users = None
while num_users != num:
    num_users = input()
    if num_users.isdigit() : 
        num_users = int(num_users)
        if num_users<num : 
            print("Загаданное число больше")
        elif num_users>num : 
            print("Загаданное число меньше")
else : 
    print("Вы угадали")
    