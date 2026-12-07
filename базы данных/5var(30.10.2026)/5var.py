import sqlite3

conn = sqlite3.connect("my_database.db")
cur = conn.cursor()

cur.executescript("""
PRAGMA foreign_keys = ON;

CREATE TABLE IF NOT EXISTS menu(
    id INTEGER PRIMARY KEY,
    name TEXT NOT NULL
);

CREATE TABLE IF NOT EXISTS creator(
    id INTEGER PRIMARY KEY,
    nickname TEXT NOT NULL,
    email TEXT NOT NULL,
    password TEXT NOT NULL
);

CREATE TABLE IF NOT EXISTS content(
    id INTEGER PRIMARY KEY,
    name TEXT NOT NULL,
    description TEXT NOT NULL,
    content_body TEXT NOT NULL,
    creator_id INTEGER,
    menu_id INTEGER,
    FOREIGN KEY (creator_id) REFERENCES creator(id) ON DELETE SET NULL,
    FOREIGN KEY (menu_id) REFERENCES menu(id) ON DELETE SET NULL
);
""")
conn.commit()

def del_element(id: int, table: str) -> None:
    cur.execute(f"DELETE FROM {table} WHERE id = ?", (id,))
    conn.commit()
    print(f"[{table}] id - {id}: удалено")

def is_skip(params: list) -> bool:
    if not any(params):
        print("[Пропуск] Параметры не переданы")
        return True
    else: return False


def add_menu(id: int, name: str) -> None:
    cur.execute("INSERT INTO menu(id, name) VALUES(?, ?)", (id, name))
    conn.commit()
    print(f"меню '{name}' добавлено")

def edit_menu(id: int, name: str = None) -> None:
    if is_skip([name]): return

    cur.execute("UPDATE menu SET name=? WHERE id=?", (name, id))
    conn.commit()
    print(f"id - {id}: имя изменено ({name})")


def add_creator(id: int, nickname: str, email: str, password: str) -> None:
    cur.execute(
        "INSERT INTO creator(id, nickname, email, password) VALUES(?, ?, ?, ?)",
        (id, nickname, email, password)
    )
    conn.commit()
    print(f"Автор(ка) '{nickname}': добавлен(а)")

def edit_creator(
    id: int,
    nickname: str = None,
    email: str = None,
    password: str = None
) -> None:
    if is_skip([nickname, email, password]): return

    cur.execute("""
        UPDATE creator
        SET nickname = COALESCE(?, nickname),
            email = COALESCE(?, email),
            password = COALESCE(?, password)
        WHERE id = ?
    """, (nickname, email, password, id))
    conn.commit()
    print("Данные обновлены")


def is_exists_content(creator_id: int, menu_id: int) -> bool:
    is_creator_id, is_menu_id = True, True

    if creator_id is not None:
        is_creator_id = cur.execute("SELECT 1 FROM creator WHERE id = ?", (creator_id,)).fetchone()

    if menu_id is not None:
        is_menu_id = cur.execute("SELECT 1 FROM menu WHERE id = ?", (menu_id,)).fetchone()

    if not is_creator_id or not is_menu_id:
        if not is_creator_id: print(f"[Ошибка]: Автора с id {creator_id} не существует")
        if not is_menu_id: print(f"[Ошибка]: Меню с id {menu_id} не существует")
        return False
    return True

def add_content(
    id: int,
    name: str,
    description: str,
    content_body: str,
    creator_id: int,
    menu_id: int
) -> None:
    if not is_exists_content(creator_id, menu_id): return

    cur.execute("""
        INSERT INTO content(id, name, description, content_body, creator_id, menu_id)
        VALUES(?, ?, ?, ?, ?, ?)
    """, (id, name, description, content_body, creator_id, menu_id))
    conn.commit()

def edit_content(
    id: int,
    name: str = None,
    description: str = None,
    content_body: str = None,
    creator_id: int = None,
    menu_id: int = None
) -> None:
    if is_skip([name, description, content_body, creator_id, menu_id]):
        return

    if not is_exists_content(creator_id, menu_id): return

    cur.execute("""
        UPDATE content
        SET name = COALESCE(?, name),
            description = COALESCE(?, description),
            content_body = COALESCE(?, content_body),
            creator_id = COALESCE(?, creator_id),
            menu_id = COALESCE(?, menu_id)
        WHERE id = ?
    """, (name, description, content_body, creator_id, menu_id, id))
    conn.commit()
    print(f"[Контент] id - {id}: обновлён")


def get_content_report() -> None:
    query = """
        SELECT
            c.name AS content_name,
            COALESCE(m.name, 'Без меню') AS menu_name,
            COALESCE(cr.nickname, 'Неизвестен') AS author_nick,
            c.description AS annotation
        FROM content c
        LEFT JOIN menu m ON c.menu_id = m.id
        LEFT JOIN creator cr ON c.creator_id = cr.id;
    """
    cur.execute(query)
    rows = cur.fetchall()

    print("\n--- Полный отчет по контенту ---")
    if not rows:
        print("Контент пока не добавлен.")
        return

    for row in rows:
        print(f"Контент: {row[0]}")
        print(f"Раздел (меню): {row[1]}")
        print(f"Автор: {row[2]}")
        print(f"Аннотация: {row[3]}")
        print("-" * 30)

def get_creators_stat() -> None:
    query = """
        SELECT
            cr.nickname,
            COUNT(c.id) AS content_count
        FROM creator cr
        LEFT JOIN content c ON cr.id = c.creator_id
        GROUP BY cr.id, cr.nickname;
    """
    cur.execute(query)
    rows = cur.fetchall()

    print("\n--- Статистика по авторам ---")
    if not rows:
        print("Авторы не найдены.")
        return

    for nickname, count in rows:
        print(f"Автор: {nickname} | Добавлено материалов: {count}")
    print("-" * 30)


def report() -> None:
    print("\n" + "=" * 40)

    print("\n--- ТАБЛИЦА: menu ---")
    cur.execute("SELECT id, name FROM menu")
    menus = cur.fetchall()
    if menus:
        for m in menus:
            print(f"ID: {m[0]} | Название: {m[1]}")
    else:
        print("Таблица пуста.")

    print("\n--- ТАБЛИЦА: creator ---")
    cur.execute("SELECT id, nickname, email, password FROM creator")
    creators = cur.fetchall()
    if creators:
        for cr in creators:
            print(f"ID: {cr[0]} | Ник: {cr[1]} | Email: {cr[2]} | Пароль: {cr[3]}")
    else:
        print("Таблица пуста.")

    print("\n--- ТАБЛИЦА: content ---")
    cur.execute("SELECT id, name, description, content_body, creator_id, menu_id FROM content")
    contents = cur.fetchall()
    if contents:
        for cnt in contents:
            print(f"ID: {cnt[0]} | Название: {cnt[1]} | Описание: {cnt[2]} | Текст: {cnt[3]} | ID автора: {cnt[4]} | ID меню: {cnt[5]}")
    else:
        print("Таблица пуста.")
    print("=" * 40)



def create_table() -> None:
    while True:
        print(
            "\n1. Добавить меню\n"
            "2. Добавить автора\n"
            "3. Добавить контент\n"
            "4. Полный отчёт\n"
            "0. Назад"
            )

        choice = input("Выбор: ").strip()

        match choice:
            case "1":
                try:
                    m_id = int(input("Введите ID меню: "))
                    m_name = input("Введите название меню: ").strip()
                    add_menu(m_id, m_name)
                except ValueError:
                    print("только целое число")
            case "2":
                try:
                    c_id = int(input("Введите ID автора: "))
                    nickname = input("Введите ник автора: ").strip()
                    email = input("Введите email: ").strip()
                    password = input("Введите пароль: ").strip()
                    add_creator(c_id, nickname, email, password)
                except ValueError:
                    print("только целое число")
            case "3":
                try:
                    cnt_id = int(input("Введите ID контента: "))
                    name = input("Введите название контента: ").strip()
                    desc = input("Введите аннотацию (описание): ").strip()
                    body = input("Введите содержание контента: ").strip()
                    cr_id_input = input("Введите ID автора (или пусто): ").strip()
                    m_id_input = input("Введите ID меню (или пусто): ").strip()

                    cr_id = int(cr_id_input) if cr_id_input else None
                    m_id = int(m_id_input) if m_id_input else None

                    add_content(cnt_id, name, desc, body, cr_id, m_id)
                    print("[Успех] Контент добавлен!")
                except ValueError:
                    print("только целое число")
            case "4": report()
            case "0":
                break


def interface():
    while True:


        print(
            "\n1. Контент (запрос: название, меню, ник автора, аннотация)\n"
            "2. Авторы (запрос: автор, количество добавленного контента)\n"
            "3. Добавление данных в таблицы\n"
            "0. Выход"
            )
        choice = input("Выбор: ").strip()

        match choice:
            case "1": get_content_report()
            case "2": get_creators_stat()
            case "3": create_table()
            case "4": report()
            case "0" | "":
                print("Выход из программы...")
                break


interface()
