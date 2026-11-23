from storage import storage
db = storage()
class vul():
    vul_list = []
    def __init__(self):
        pass
    
    def new_vul(self):
        name_vul = input('Введите имя уязвимости: ')
        place_vul = input('Введите место уязвимости: ')
        crit_vul = input('Введите критичность: ')
        
        db.add_vul(name_vul, place_vul, crit_vul)

    def see_vul(self):
        result = db.see_vul_db()
        for r in result:
            print(f'id:{r[0]} Имя:{r[1]} Место:{r[2]} Критичность:{r[3]}\n')
            
    def del_vul(self):
        while True:
            try:
                what_delete = int(input('Введите id удаляемого обьекта: '))
            except ValueError:
                print('Введите цифровое значение id')
                continue
            result = db.see_vul_db()
            found = False
            for r in result:
                if what_delete == r[0]:
                    found = True
                    break
            if found:
                db.del_vul_db(what_delete)
                break
            if not found:
                print('id указан не верно')
            
    def change_vul(self):
        while True:
            while True:
                try:
                    print(f'1. Изменить место\n2. Изменить имя\n3. Изменить критичность\n0. Выход')
                    answ_change = int(input('Выберите вариант: '))
                    break
                except ValueError:
                    print('Введите цифровым значением')
                    continue
            if answ_change == 1:
                found = False
                while True:
                    try:
                        placeid = int(input('Введите id изминяего места: '))
                    except ValueError:
                        print('Введите цифровое значение!')
                        continue
                    newplacei = input('Введите новое место: ')
                    for dbs in db.see_vul_db():
                        if dbs[0] == placeid:
                            found = True
                            break
                    if found:
                        db.change_vul_place(newplacei, placeid)
                        break
                    if not found:
                        print('Неверный id')
            if answ_change == 2:
                found = False
                while True:
                    try:
                        nameid = int(input('Введите id изменяемово имени: '))
                    except ValueError:
                        print('Введите цифровое значение!')
                        continue
                    newnames = input('Введите новое имя: ')
                    for dbs in db.see_vul_db():
                        if dbs[0] == nameid:
                            found = True
                            break
                    if found:
                        db.change_vul_name(newnames, nameid)
                        break
                    if not found:
                        print('Неверный id')
            if answ_change == 3:
                found = False
                while True:
                    try:
                        critid = int(input('Введите id изменяемой критичности: '))
                    except ValueError:
                        print('Введите цифровое значение!')
                        continue
                    newcrits = input('Введите новый показатель критичности: ')
                    for dbs in db.see_vul_db():
                        if dbs[0] == critid:
                            found = True
                            break
                    if found:
                        db.change_сrit(newcrits, critid)
                        break
                    if not found:
                        print('Неверный id')
            if answ_change == 0:
                break
        
    def search(self):
        while True:
            try:
                print(f'1. Поиск по месту 2. Поиск по имени 3. Поиск по критичности 4. Поиск по id')
                answ = int(input('Введите вариант цифровым значением: '))
                break
            except ValueError:
                print('Введите вариант ЦИФРОВЫМ! значением')
        if answ == 1:
            while True:
                found = False
                idfos = input('Введите место для поиска соблюдая регистр: ')
                result = db.see_vul_db()
                for r in result:
                    if idfos == r[2]:
                        found = True
                        break
                if found:
                    result = db.search_db_place(idfos)
                    for r in result:
                        print(f'id:{r[0]} Имя:{r[1]} Место:{r[2]} Кртичность:{r[3]}')
                    break
                if not found:
                    print('Неверное место')
        
        if answ == 2:
            while True:
                found = False
                namefos = input('Введите имя для поиска соблюдая регистр: ')
                result = db.see_vul_db()
                for r in result:
                    if namefos == r[1]:
                        found = True
                        break
                if found:
                    result = db.search_db_name(namefos)
                    for r in result:
                        print(f'id:{r[0]} Имя:{r[1]} Место:{r[2]} Кртичность:{r[3]}')
                    break
                if not found:
                    print('Неверное имя')
        
        if answ == 3:
            while True:
                found = False
                critfos = input('Введите критичность для поиска соблюдая регистр: ')
                result = db.see_vul_db()
                for r in result:
                    if critfos == r[3]:
                        found = True
                        break
                if found:
                    result = db.search_db_ctir(critfos)
                    for r in result:
                        print(f'id:{r[0]} Имя:{r[1]} Место:{r[2]} Кртичность:{r[3]}')
                    break
                if not found:
                    print('Неверная критичность')
        
        if answ == 4:
            while True:
                found = False
                while True:
                    try:
                        idfos = int(input('Введите id цифровым значением: '))
                        break
                    except ValueError:
                        print('Введите id ЦИФРОВЫМ!!! значением')
                result = db.see_vul_db()
                for r in result:
                    if idfos == r[0]:
                        found = True
                        break
                if found:
                    result = db.search_db_id(idfos)
                    for r in result:
                        print(f'id:{r[0]} Имя:{r[1]} Место:{r[2]} Кртичность:{r[3]}')
                    break
                if not found:
                    print('Неверный id')
v = vul()
v.see_vul()
v.search()
