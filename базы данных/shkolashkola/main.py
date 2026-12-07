import sqlite3

conn = sqlite3.connect('football.db')
cursor = conn.cursor()

cursor.executescript('''
    PRAGMA foreign_keys = ON;

    CREATE TABLE IF NOT EXISTS stadiums (
        id INTEGER PRIMARY KEY,
        name TEXT NOT NULL,
        city TEXT NOT NULL,
        capacity INTEGER
    );

    CREATE TABLE IF NOT EXISTS teams (
        id INTEGER PRIMARY KEY,
        name TEXT NOT NULL,
        founded_year INTEGER,
        head_coach TEXT,
        stadium_id INTEGER,
        FOREIGN KEY (stadium_id) REFERENCES stadiums (id) ON DELETE SET NULL
    );

    CREATE TABLE IF NOT EXISTS players (
        id INTEGER PRIMARY KEY,
        full_name TEXT NOT NULL,
        position TEXT NOT NULL,
        number INTEGER,
        team_id INTEGER,
        FOREIGN KEY (team_id) REFERENCES teams (id) ON DELETE CASCADE
    );

    CREATE TABLE IF NOT EXISTS matches (
        id INTEGER PRIMARY KEY,
        match_date TEXT NOT NULL,
        tournament TEXT NOT NULL,
        home_team_id INTEGER,
        away_team_id INTEGER,
        score TEXT,
        FOREIGN KEY (home_team_id) REFERENCES teams (id) ON DELETE CASCADE,
        FOREIGN KEY (away_team_id) REFERENCES teams (id) ON DELETE CASCADE
    );
''')
conn.commit()


def add_stadium(record_id, name, city, capacity):
    try:
        cursor.execute(
            "INSERT INTO stadiums (id, name, city, capacity) VALUES (?, ?, ?, ?)",
            (record_id, name, city, capacity)
        )
        conn.commit()
        print("Стадион успешно добавлен.")
    except sqlite3.IntegrityError:
        print("Ошибка: Стадион с таким ID уже существует!")


def delete_stadium(record_id):
    cursor.execute("DELETE FROM stadiums WHERE id = ?", (record_id,))
    conn.commit()
    print("Стадион удален.")


def add_team(record_id, name, founded_year, head_coach, stadium_id):
    try:
        cursor.execute(
            "INSERT INTO teams (id, name, founded_year, head_coach, stadium_id) VALUES (?, ?, ?, ?, ?)",
            (record_id, name, founded_year, head_coach, stadium_id)
        )
        conn.commit()
        print("Команда успешно добавлена.")
    except sqlite3.IntegrityError:
        print("Ошибка: Проверьте ID стадиона или уникальность ID команды.")


def delete_team(record_id):
    cursor.execute("DELETE FROM teams WHERE id = ?", (record_id,))
    conn.commit()
    print("Команда удалена (связанные игроки и матчи также удалены).")


def add_player(record_id, full_name, position, number, team_id):
    try:
        cursor.execute(
            "INSERT INTO players (id, full_name, position, number, team_id) VALUES (?, ?, ?, ?, ?)",
            (record_id, full_name, position, number, team_id)
        )
        conn.commit()
        print("Игрок успешно добавлен.")
    except sqlite3.IntegrityError:
        print("Ошибка: Проверьте ID команды или уникальность ID игрока.")


def delete_player(record_id):
    cursor.execute("DELETE FROM players WHERE id = ?", (record_id,))
    conn.commit()
    print("Игрок удален.")


def add_match(record_id, match_date, tournament, home_id, away_id, score):
    try:
        cursor.execute(
            "INSERT INTO matches (id, match_date, tournament, home_team_id, away_team_id, score) VALUES (?, ?, ?, ?, ?, ?)",
            (record_id, match_date, tournament, home_id, away_id, score)
        )
        conn.commit()
        print("Матч успешно добавлен.")
    except sqlite3.IntegrityError:
        print("Ошибка: Проверьте ID команд.")


def delete_match(record_id):
    cursor.execute("DELETE FROM matches WHERE id = ?", (record_id,))
    conn.commit()
    print("Матч удален.")


def show_analytics():
    print("\n" + "=" * 65)
    print(" 1. СОСТАВЫ КОМАНД И ИХ СТАДИОНЫ:")
    print("=" * 65)
    cursor.execute("""
        SELECT t.name, t.head_coach, COALESCE(s.name, 'Без стадиона'), COUNT(p.id)
        FROM teams t
        LEFT JOIN stadiums s ON t.stadium_id = s.id
        LEFT JOIN players p ON t.id = p.team_id
        GROUP BY t.id, t.name
    """)
    for name, coach, stadium, player_count in cursor.fetchall():
        print(f"Клуб: «{name}» | Тренер: {coach}")
        print(f"    - Стадион: {stadium}")
        print(f"    - Игроков в заявке: {player_count}")
        print("-" * 50)

    print("\n" + "=" * 65)
    print(" 2. КАЛЕНДАРЬ И РЕЗУЛЬТАТЫ МАТЧЕЙ:")
    print("=" * 65)
    cursor.execute("""
        SELECT m.match_date, m.tournament, th.name, ta.name, m.score
        FROM matches m
        JOIN teams th ON m.home_team_id = th.id
        JOIN teams ta ON m.away_team_id = ta.id
    """)
    for match_date, tournament, home_team, away_team, score in cursor.fetchall():
        print(f"[{match_date}] ({tournament}) {home_team} vs {away_team} — Счёт: {score}")


def show_all_tables():
    print("\n" + "=" * 60)
    print(" ТАБЛИЦА: СТАДИОНЫ")
    print("=" * 60)
    cursor.execute("SELECT * FROM stadiums")
    for row in cursor.fetchall():
        print(f"ID: {row[0]} | {row[1]} (г. {row[2]}) | Вместимость: {row[3]}")

    print("\n" + "=" * 60)
    print(" ТАБЛИЦА: КОМАНДЫ")
    print("=" * 60)
    cursor.execute("SELECT * FROM teams")
    for row in cursor.fetchall():
        print(f"ID: {row[0]} | Клуб: {row[1]} | Год: {row[2]} | Тренер: {row[3]} | ID стадиона: {row[4]}")

    print("\n" + "=" * 60)
    print(" ТАБЛИЦА: ИГРОКИ")
    print("=" * 60)
    cursor.execute("SELECT * FROM players")
    for row in cursor.fetchall():
        print(f"ID: {row[0]} | {row[1]} | Амплуа: {row[2]} | №{row[3]} | ID команды: {row[4]}")

    print("\n" + "=" * 60)
    print(" ТАБЛИЦА: МАТЧИ")
    print("=" * 60)
    cursor.execute("SELECT * FROM matches")
    for row in cursor.fetchall():
        print(f"ID: {row[0]} | Дата: {row[1]} | Турнир: {row[2]} | Команды (ID): {row[3]} vs {row[4]} | Счёт: {row[5]}")


def print_ls(list: list) -> None:
    for i in list: print(i)


def redactor_menu():
    menu_list = [
        "1. Стадион",
        "2. Команда",
        "3. Игрок",
        "4. Матч"
        ]

    while True:
        print("\nДействия: добавить/удалить")
        print_ls(menu_list)

        choice = input("Выберите пункт: ")

        match choice:
            case '1':
                sub_choice = input("1 - Добавить, 2 - Удалить: ")
                if sub_choice == '1':
                    add_stadium(int(input("ID: ")), input("Название: "), input("Город: "), int(input("Вместимость: ")))
                elif sub_choice == '2':
                    delete_stadium(int(input("ID стадиона для удаления: ")))
            case '2':
                sub_choice = input("1 - Добавить, 2 - Удалить: ")
                if sub_choice == '1':
                    add_team(int(input("ID: ")), input("Название клуба: "), int(input("Год основания: ")), input("Тренер: "), int(input("ID стадиона: ")))
                elif sub_choice == '2':
                    delete_team(int(input("ID команды для удаления: ")))
            case '3':
                sub_choice = input("1 - Добавить, 2 - Удалить: ")
                if sub_choice == '1':
                    add_player(int(input("ID: ")), input("ФИО игрока: "), input("Амплуа: "), int(input("Номер: ")), int(input("ID команды: ")))
                elif sub_choice == '2':
                    delete_player(int(input("ID игрока для удаления: ")))
            case '4':
                sub_choice = input("1 - Добавить, 2 - Удалить: ")
                if sub_choice == '1':
                    add_match(int(input("ID: ")), input("Дата (ДД.ММ.ГГГГ): "), input("Турнир: "), int(input("ID хозяев: ")), int(input("ID гостей: ")), input("Счёт (например, 2:1): "))
                elif sub_choice == '2':
                    delete_match(int(input("ID матча для удаления: ")))
            case '0' | '': break
            case _: print("Попробуйте ввести что-то другое")



def main_menu():
        menu_list = [
        "1. Действия над таблицами",
        "2. Запросы",
        "3. Вывести 4 таблицы",
        "0. Выход"
        ]

    while True:
        print("\nфутбол")
        print_ls(menu_list)

        choice = input("Выберите пункт: ")

        match choice:
            case '1': redactor_menu()
            case '2': show_analytics()
            case '3': show_all_tables()
            case '0' | '':
                conn.close()
                print("Выход из программы.")
                break
            case _: print("Попробуйте ввести что-то другое")

if __name__ == '__main__':
    main_menu()
