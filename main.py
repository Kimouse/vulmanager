from vul import vul

n = 0
v = vul()
def main():
    print('Меню <VM>')
if __name__ == '__main__':
    main()

while n == 0:
    print('Меню:', '\n', '1. Добавить уязвимость', '\n', '2. Удалить уязвимость', '\n', '3. Изменить параметры уязвимости', '\n', '4. Просмотр уязвимостей', '\n', '5. Поиск уязвимостей', '\n', '6. Выход', '\n')
    try:
        answ = int(input('Выберите вариант: '))
    except ValueError:
        print('Ошибка ввода!')
    if answ == 1:
        v.new_vul()
    if answ == 2:
        v.del_vul()
    if answ == 3:
        v.change_vul()
    if answ == 4:
        v.see_vul()
    if answ == 5:
        v.search()
    if answ == 6:
        n = 1