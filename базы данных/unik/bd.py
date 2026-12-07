import sqlite3
import time

conn = sqlite3.connect('university.db')
cur = conn.cursor()
cur.execute("PRAGMA foreign_keys = ON;")

cur.executescript("""
CREATE TABLE IF NOT EXISTS kafedra(
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    nazvanie TEXT NOT NULL,
    institut TEXT
);

CREATE TABLE IF NOT EXISTS dolzhnost(
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    nazvanie TEXT NOT NULL
);

CREATE TABLE IF NOT EXISTS prepodavatel(
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    fio TEXT NOT NULL,
    vozrast INTEGER,
    id_kafedra INTEGER,
    id_dolzhnost INTEGER,
    FOREIGN KEY (id_kafedra) REFERENCES kafedra(id) ON DELETE SET NULL,
    FOREIGN KEY (id_dolzhnost) REFERENCES dolzhnost(id) ON DELETE SET NULL
);
""")
conn.commit()



def add_kafedra(nazvanie, institut):
    cur.execute("INSERT INTO kafedra(nazvanie, institut) VALUES(?, ?)",
                (nazvanie, institut))
    conn.commit()
    print(f"Добавлена кафедра: {nazvanie}")

def edit_kafedra(kid, nazvanie=None, institut=None):
    if nazvanie:
        cur.execute("UPDATE kafedra SET nazvanie=? WHERE id=?", (nazvanie, kid))
    if institut:
        cur.execute("UPDATE kafedra SET institut=? WHERE id=?", (institut, kid))
    conn.commit()

def delete_kafedra(kid):
    cur.execute("DELETE FROM kafedra WHERE id=?", (kid,))
    conn.commit()
    print(f"Кафедра {kid} удалена, у связанных преподавателей id_kafedra = NULL")

def add_dolzhnost(nazvanie):
    cur.execute("INSERT INTO dolzhnost(nazvanie) VALUES(?)", (nazvanie,))
    conn.commit()

def edit_dolzhnost(did, nazvanie):
    cur.execute("UPDATE dolzhnost SET nazvanie=? WHERE id=?", (nazvanie, did))
    conn.commit()

def delete_dolzhnost(did):
    cur.execute("DELETE FROM dolzhnost WHERE id=?", (did,))
    conn.commit()

def add_prepodavatel(fio, vozrast, id_kaf, id_dol):
    if id_kaf and not cur.execute("SELECT 1 FROM kafedra WHERE id=?", (id_kaf,)).fetchone():
        print("Ошибка: кафедры с таким id нет"); return
    if id_dol and not cur.execute("SELECT 1 FROM dolzhnost WHERE id=?", (id_dol,)).fetchone():
        print("Ошибка: должности с таким id нет"); return
    cur.execute("""INSERT INTO prepodavatel(fio, vozrast, id_kafedra, id_dolzhnost)
                   VALUES(?, ?, ?, ?)""", (fio, vozrast, id_kaf, id_dol))
    conn.commit()
    print(f"Добавлен преподаватель: {fio}")

def edit_prepodavatel(pid, fio=None, vozrast=None, id_kaf=None, id_dol=None):
    if fio:
        cur.execute("UPDATE prepodavatel SET fio=? WHERE id=?", (fio, pid))
    if vozrast is not None:
        cur.execute("UPDATE prepodavatel SET vozrast=? WHERE id=?", (vozrast, pid))
    if id_kaf is not None:
        cur.execute("UPDATE prepodavatel SET id_kafedra=? WHERE id=?", (id_kaf, pid))
    if id_dol is not None:
        cur.execute("UPDATE prepodavatel SET id_dolzhnost=? WHERE id=?", (id_dol, pid))
    conn.commit()

def delete_prepodavatel(pid):
    cur.execute("DELETE FROM prepodavatel WHERE id=?", (pid,))
    conn.commit()
    print(f"Преподаватель {pid} удалён")



def menu():
    while True:
        time.sleep(2)

        print("""
=== МЕНЮ ===
1. Добавить кафедру
2. Добавить должность
3. Добавить преподавателя
4. Изменить преподавателя
5. Удалить преподавателя
6. Удалить кафедру
7. Вывести отчёт (п.3 ТЗ)
0. Выход
""")
        c = input("Выбор: ").strip()
        if c == "1":
            add_kafedra(input("Название: "), input("Институт: "))
        elif c == "2":
            add_dolzhnost(input("Название должности: "))
        elif c == "3":
            add_prepodavatel(
                input("ФИО: "),
                int(input("Возраст: ") or 0),
                int(input("ID кафедры: ") or 0),
                int(input("ID должности: ") or 0),
            )
        elif c == "4":
            pid = int(input("ID преподавателя: "))
            edit_prepodavatel(
                pid,
                fio=input("Новое ФИО (Enter — пропустить): ") or None,
                vozrast=int(input("Новый возраст: ") or 0) or None,
            )
        elif c == "5":
            delete_prepodavatel(int(input("ID преподавателя: ")))
        elif c == "6":
            delete_kafedra(int(input("ID кафедры: ")))
        elif c == "7":
            report()
        elif c == "0":
            break




def report():
    print("\n=== Отчёт по преподавателям ===")
    print(f"{"=== Список должностей ===":^30}")
    print("-" * 30)
    cur.execute("""
        SELECT d.id,
               d.nazvanie,
               COUNT(p.id) AS cnt
        FROM dolzhnost d
        LEFT JOIN prepodavatel p ON p.id_dolzhnost = d.id
        GROUP BY d.id
        ORDER BY d.id;
    """)
    rows = cur.fetchall()
    if not rows:
        print("Должностей нет.")
    else:
        print(f"{'ID долж.':<10} {'Должность':<30}") # {'Преподавателей':<15}
        print("-" * 30)
        for did, nazv, cnt in rows:
            print(f"{did:<10} {nazv:<30}") #  {cnt:<15}
        print("-" * 30)


    print(f"\n=== Список преподавателей ===")
    print("-" * 70)
    cur.execute("""
        SELECT p.id,
               p.fio,
               p.vozrast,
               p.id_kafedra,
               IFNULL(k.nazvanie, '—') AS kaf,
               p.id_dolzhnost,
               IFNULL(d.nazvanie, '—') AS dol
        FROM prepodavatel p
        LEFT JOIN kafedra k   ON k.id = p.id_kafedra
        LEFT JOIN dolzhnost d ON d.id = p.id_dolzhnost
        ORDER BY p.id;
    """)
    rows = cur.fetchall()
    if not rows:
        print("Преподавателей нет.")
    else:
        print(f"{'ID':<4} {'ФИО':<35} {'Возр.':<6} "
              f"{'ID каф.':<9} " # {'Кафедра':<20}
              f"{'ID долж.':<10}") # {'Должность':<20}
        print("-" * 70)
        for pid, fio, vozr, id_kaf, kaf, id_dol, dol in rows:
            id_kaf_str = "—" if id_kaf is None else str(id_kaf)
            id_dol_str = "—" if id_dol is None else str(id_dol)
            vozr_str   = "—" if vozr is None else str(vozr)
            print(f"{pid:<4} {fio:<35} {vozr_str:<6} "
                  f"{id_kaf_str:<9} " # {kaf:<20}
                  f"{id_dol_str:<10}") # {dol:<20}
        print("-" * 70)


    print(f"\n=== Список кафедр ===")
    print("-" * 50)
    cur.execute("""
        SELECT k.id,
               k.nazvanie,
               IFNULL(k.institut, '—') AS institut,
               COUNT(p.id) AS cnt
        FROM kafedra k
        LEFT JOIN prepodavatel p ON p.id_kafedra = k.id
        GROUP BY k.id
        ORDER BY k.id;
    """)
    rows = cur.fetchall()
    if not rows:
        print("Кафедр нет.")
    else:
        print(f"{'ID каф.':<9} {'Кафедра':<25} {'Институт':<25}") # {'Преподавателей':<15}
        print("-" * 50)
        for kid, nazv, inst, cnt in rows:
            print(f"{kid:<9} {nazv:<25} {inst:<25}") #  {cnt:<15}
        print("-" * 50)

menu()
