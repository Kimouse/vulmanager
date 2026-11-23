import sqlite3
class storage():
    def __init__(self): 
        self.conn = sqlite3.connect('vulmanager.db') # Создаем файл(если уже есть подключается к нему) базы данных и подключаем его к переменной
        self.cursor = self.conn.cursor() # Создаем курсор на основе этой переменной(курсор отправляет питон запросы в скл)
        self.cursor.execute('''CREATE TABLE if NOT EXISTS vul ( 
        id INTEGER PRIMARY KEY,
        name TEXT,
        place TEXT,
        crit TEXT
        )''') # командой execute мы перезодим в язык скл и пишем уже на его языке
        self.conn.commit() # Так мы сохраним изменения в базе данных

    def add_vul(self, name, place, crit):
        self.cursor.execute('INSERT INTO vul(name, place, crit) VALUES (?, ?, ?)', (name, place, crit))

    def see_vul_db(self):
        self.cursor.execute('SELECT * FROM vul')
        return self.cursor.fetchall()

    def del_vul_db(self, object_del):
        self.cursor.execute('''
        DELETE
        FROM vul
        Where id = ?
    ''', object_del,)
        self.conn.commit
    
    def change_vul_place(self, newplace, ids):
        self.conn.execute('''
        UPDATE vul
        SET place = ?
        WHERE id = ?
        ''', (newplace, ids))
        self.conn.commit()
    
    def change_vul_name(self, newname, ids):
        self.conn.execute('''
        UPDATE vul
        SET name = ?
        WHERE id = ?
        ''', (newname, ids))
        self.conn.commit()

    def change_сrit(self, newcrit, ids):
        self.conn.execute('''
        UPDATE vul
        SET crit = ?
        WHERE id = ?
        ''', (newcrit, ids))
        self.conn.commit()

    def search_db_place(self,placedb):
        self.cursor.execute('''
        SELECT * From vul
        Where place = ?
        ''', (placedb,))
        return self.cursor.fetchall()

    def search_db_name(self, namese):
        self.cursor.execute('''
        SELECT * From vul
        Where name = ?
        ''', (namese,))
        return self.cursor.fetchall()

    
    def search_db_ctir(self, critse):
        self.cursor.execute('''
        SELECT * From vul
        Where crit = ?
        ''', (critse,))
        return self.cursor.fetchall()

    def search_db_id(self, ides):
        self.cursor.execute('''
        SELECT * From vul
        Where id = ?
        ''', (ides,))
        return self.cursor.fetchall()