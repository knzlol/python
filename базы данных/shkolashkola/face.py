import sqlite3
import tkinter as tk
from tkinter import filedialog, messagebox, ttk
from docx import Document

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

current_role = None
current_team_id = None
current_username = ""
root = None


def clear_window():
    for widget in root.winfo_children():
        widget.destroy()


def show_login_screen():
    clear_window()

    frame = tk.Frame(root, padx=20, pady=20)
    frame.pack(expand=True)

    tk.Label(
        frame, text="Авторизация в системе", font=("Arial", 16, "bold")
    ).pack(pady=10)

    tk.Label(frame, text="Логин:", font=("Arial", 11)).pack(
        anchor="w", pady=(10, 0)
    )
    login_entry = tk.Entry(frame, font=("Arial", 11))
    login_entry.pack(fill="x", pady=5)

    tk.Label(frame, text="Пароль:", font=("Arial", 11)).pack(
        anchor="w", pady=(10, 0)
    )
    pass_entry = tk.Entry(frame, show="*", font=("Arial", 11))
    pass_entry.pack(fill="x", pady=5)

    tk.Button(
        frame,
        text="Войти",
        bg="#4CAF50",
        fg="white",
        font=("Arial", 11, "bold"),
        command=lambda: verify_login(login_entry, pass_entry),
    ).pack(fill="x", pady=15)


def verify_login(login_entry, pass_entry):
    global current_role, current_team_id, current_username

    login = login_entry.get().strip().lower()
    password = pass_entry.get().strip()

    if login == "админ" and password == "789":
        current_role = "Администратор"
        current_username = "Администратор"
    elif login == "тренер" and password == "456":
        current_role = "Тренер"
        current_username = "Тренер"
        cursor.execute("SELECT id FROM teams LIMIT 1")
        res = cursor.fetchone()
        current_team_id = res[0] if res else 1
    elif login == "игрок" and password == "123":
        current_role = "Участник"
        current_username = "Игрок"
        cursor.execute("SELECT id FROM teams LIMIT 1")
        res = cursor.fetchone()
        current_team_id = res[0] if res else 1
    else:
        messagebox.showerror("Ошибка", "Неверный логин или пароль!")
        return

    show_main_interface()


def create_table_view(parent, columns):
    frame = tk.Frame(parent)
    frame.pack(fill="both", expand=True, padx=5, pady=5)

    tree = ttk.Treeview(frame, columns=columns, show="headings")
    for col in columns:
        tree.heading(col, text=col)
        tree.column(col, width=120, anchor="center")

    scrollbar = ttk.Scrollbar(frame, orient="vertical", command=tree.yview)
    tree.configure(yscrollcommand=scrollbar.set)

    tree.pack(side="left", fill="both", expand=True)
    scrollbar.pack(side="right", fill="y")
    return tree


def delete_record(table_name, tree_widget, reload_func):
    selected_item = tree_widget.selection()
    if not selected_item:
        messagebox.showwarning("Внимание", "Выберите строку для удаления!")
        return

    record_id = tree_widget.item(selected_item)["values"][0]

    if current_role == "Тренер" and table_name == "players":
        cursor.execute("SELECT team_id FROM players WHERE id = ?", (record_id,))
        res = cursor.fetchone()
        if res and res[0] != current_team_id:
            messagebox.showerror(
                "Ошибка", "Вы можете удалять игроков только своей команды!"
            )
            return

    try:
        cursor.execute(f"DELETE FROM {table_name} WHERE id = ?", (record_id,))
        conn.commit()
        reload_func()
        messagebox.showinfo("Успех", "Запись удалена!")
    except Exception as e:
        messagebox.showerror("Ошибка", f"Не удалось удалить запись: {e}")


def export_table_to_docx(tree_widget, title):
    items = tree_widget.get_children()
    if not items:
        messagebox.showwarning("Внимание", "Таблица пуста, нечего экспортировать!")
        returnй

    file_path = filedialog.asksaveasfilename(
        defaultextension=".docx",
        filetypes=[("Документ Word", "*.docx")],
        initialfile=f"{title}.docx",
        title="Сохранить таблицу в DOCX",
    )
    if not file_path:
        return

    try:
        doc = Document()
        doc.add_heading(title, level=1)

        columns = tree_widget["columns"]
        table = doc.add_table(rows=1, cols=len(columns))
        table.style = "Table Grid"

        # Заголовки
        hdr_cells = table.rows[0].cells
        for i, col_name in enumerate(columns):
            hdr_cells[i].text = str(col_name)

        # Строки данных
        for item in items:
            row_values = tree_widget.item(item)["values"]
            row_cells = table.add_row().cells
            for i, val in enumerate(row_values):
                row_cells[i].text = str(val) if val is not None else ""

        doc.save(file_path)
        messagebox.showinfo("Успех", f"Файл успешно сохранён:\n{file_path}")
    except Exception as e:
        messagebox.showerror("Ошибка", f"Не удалось сохранить файл: {e}")


def add_player_dialog(reload_func):
    top = tk.Toplevel(root)
    top.title("Добавить игрока")
    top.geometry("300x350")

    tk.Label(top, text="ID:").pack(anchor="w", padx=10)
    e_id = tk.Entry(top)
    e_id.pack(fill="x", padx=10)
    tk.Label(top, text="ФИО:").pack(anchor="w", padx=10)
    e_name = tk.Entry(top)
    e_name.pack(fill="x", padx=10)
    tk.Label(top, text="Амплуа:").pack(anchor="w", padx=10)
    e_pos = tk.Entry(top)
    e_pos.pack(fill="x", padx=10)
    tk.Label(top, text="Номер:").pack(anchor="w", padx=10)
    e_num = tk.Entry(top)
    e_num.pack(fill="x", padx=10)

    if current_role != "Тренер":
        tk.Label(top, text="ID команды:").pack(anchor="w", padx=10)
        e_team = tk.Entry(top)
        e_team.pack(fill="x", padx=10)
        e_team.insert(0, "1")

    def save():
        try:
            t_id = (
                current_team_id
                if current_role == "Тренер"
                else int(e_team.get())
            )
            cursor.execute(
                "INSERT INTO players (id, full_name, position, number, team_id) VALUES (?, ?, ?, ?, ?)",
                (int(e_id.get()), e_name.get(), e_pos.get(), int(e_num.get()), t_id),
            )
            conn.commit()
            reload_func()
            top.destroy()
            messagebox.showinfo("Успех", "Игрок добавлен!")
        except Exception as e:
            messagebox.showerror("Ошибка", f"Ошибка: {e}")

    tk.Button(
        top, text="Сохранить", bg="#4CAF50", fg="white", command=save
    ).pack(pady=15)


def add_stadium_dialog(reload_func):
    top = tk.Toplevel(root)
    top.title("Добавить стадион")
    top.geometry("300x300")

    tk.Label(top, text="ID:").pack(anchor="w", padx=10)
    e_id = tk.Entry(top)
    e_id.pack(fill="x", padx=10)
    tk.Label(top, text="Название:").pack(anchor="w", padx=10)
    e_name = tk.Entry(top)
    e_name.pack(fill="x", padx=10)
    tk.Label(top, text="Город:").pack(anchor="w", padx=10)
    e_city = tk.Entry(top)
    e_city.pack(fill="x", padx=10)
    tk.Label(top, text="Вместимость:").pack(anchor="w", padx=10)
    e_cap = tk.Entry(top)
    e_cap.pack(fill="x", padx=10)

    def save():
        try:
            cursor.execute(
                "INSERT INTO stadiums (id, name, city, capacity) VALUES (?, ?, ?, ?)",
                (int(e_id.get()), e_name.get(), e_city.get(), int(e_cap.get())),
            )
            conn.commit()
            reload_func()
            top.destroy()
            messagebox.showinfo("Успех", "Стадион добавлен!")
        except Exception as e:
            messagebox.showerror("Ошибка", f"Ошибка: {e}")

    tk.Button(
        top, text="Сохранить", bg="#4CAF50", fg="white", command=save
    ).pack(pady=15)


def add_team_dialog(reload_func):
    top = tk.Toplevel(root)
    top.title("Добавить команду")
    top.geometry("300x350")

    tk.Label(top, text="ID:").pack(anchor="w", padx=10)
    e_id = tk.Entry(top)
    e_id.pack(fill="x", padx=10)
    tk.Label(top, text="Название:").pack(anchor="w", padx=10)
    e_name = tk.Entry(top)
    e_name.pack(fill="x", padx=10)
    tk.Label(top, text="Год основания:").pack(anchor="w", padx=10)
    e_year = tk.Entry(top)
    e_year.pack(fill="x", padx=10)
    tk.Label(top, text="Тренер:").pack(anchor="w", padx=10)
    e_coach = tk.Entry(top)
    e_coach.pack(fill="x", padx=10)
    tk.Label(top, text="ID стадиона:").pack(anchor="w", padx=10)
    e_stadium = tk.Entry(top)
    e_stadium.pack(fill="x", padx=10)

    def save():
        try:
            cursor.execute(
                "INSERT INTO teams (id, name, founded_year, head_coach, stadium_id) VALUES (?, ?, ?, ?, ?)",
                (
                    int(e_id.get()),
                    e_name.get(),
                    int(e_year.get()),
                    e_coach.get(),
                    int(e_stadium.get()),
                ),
            )
            conn.commit()
            reload_func()
            top.destroy()
            messagebox.showinfo("Успех", "Команда добавлена!")
        except Exception as e:
            messagebox.showerror("Ошибка", f"Ошибка: {e}")

    tk.Button(
        top, text="Сохранить", bg="#4CAF50", fg="white", command=save
    ).pack(pady=15)


def add_match_dialog(reload_func):
    top = tk.Toplevel(root)
    top.title("Добавить матч")
    top.geometry("300x350")

    tk.Label(top, text="ID:").pack(anchor="w", padx=10)
    e_id = tk.Entry(top)
    e_id.pack(fill="x", padx=10)
    tk.Label(top, text="Дата (ДД.ММ.ГГГГ):").pack(anchor="w", padx=10)
    e_date = tk.Entry(top)
    e_date.pack(fill="x", padx=10)
    tk.Label(top, text="Турнир:").pack(anchor="w", padx=10)
    e_tour = tk.Entry(top)
    e_tour.pack(fill="x", padx=10)

    tk.Label(top, text="ID хозяев:").pack(anchor="w", padx=10)
    e_home = tk.Entry(top)
    e_home.pack(fill="x", padx=10)

    if current_role == "Тренер":
        e_home.insert(0, str(current_team_id))
        e_home.config(state="disabled")

    tk.Label(top, text="ID гостей:").pack(anchor="w", padx=10)
    e_away = tk.Entry(top)
    e_away.pack(fill="x", padx=10)
    tk.Label(top, text="Счет (например, 2:1):").pack(anchor="w", padx=10)
    e_score = tk.Entry(top)
    e_score.pack(fill="x", padx=10)

    def save():
        try:
            home_id = (
                current_team_id
                if current_role == "Тренер"
                else int(e_home.get())
            )
            cursor.execute(
                "INSERT INTO matches (id, match_date, tournament, home_team_id, away_team_id, score) VALUES (?, ?, ?, ?, ?, ?)",
                (
                    int(e_id.get()),
                    e_date.get(),
                    e_tour.get(),
                    home_id,
                    int(e_away.get()),
                    e_score.get(),
                ),
            )
            conn.commit()
            reload_func()
            top.destroy()
            messagebox.showinfo("Успех", "Матч добавлен!")
        except Exception as e:
            messagebox.showerror("Ошибка", f"Ошибка: {e}")

    tk.Button(
        top, text="Сохранить", bg="#4CAF50", fg="white", command=save
    ).pack(pady=15)


def edit_team_dialog(tree_widget, reload_func):
    selected = tree_widget.selection()
    if not selected:
        messagebox.showwarning("Внимание", "Выберите команду для редактирования!")
        return

    values = tree_widget.item(selected)["values"]
    record_id = values[0]

    top = tk.Toplevel(root)
    top.title(f"Редактировать команду (ID: {record_id})")
    top.geometry("300x320")

    tk.Label(top, text="Название:").pack(anchor="w", padx=10, pady=(10, 0))
    e_name = tk.Entry(top)
    e_name.pack(fill="x", padx=10)
    e_name.insert(0, values[1])

    tk.Label(top, text="Год основания:").pack(anchor="w", padx=10)
    e_year = tk.Entry(top)
    e_year.pack(fill="x", padx=10)
    e_year.insert(0, values[2])

    tk.Label(top, text="Тренер:").pack(anchor="w", padx=10)
    e_coach = tk.Entry(top)
    e_coach.pack(fill="x", padx=10)
    e_coach.insert(0, values[3])

    tk.Label(top, text="ID стадиона:").pack(anchor="w", padx=10)
    e_stadium = tk.Entry(top)
    e_stadium.pack(fill="x", padx=10)
    if values[4] != "None" and values[4] is not None:
        e_stadium.insert(0, values[4])

    def save():
        try:
            stad_val = (
                int(e_stadium.get()) if e_stadium.get().strip() else None
            )
            cursor.execute(
                """UPDATE teams
                   SET name = ?, founded_year = ?, head_coach = ?, stadium_id = ?
                   WHERE id = ?""",
                (
                    e_name.get(),
                    int(e_year.get()),
                    e_coach.get(),
                    stad_val,
                    record_id,
                ),
            )
            conn.commit()
            reload_func()
            top.destroy()
            messagebox.showinfo("Успех", "Данные команды обновлены!")
        except Exception as e:
            messagebox.showerror("Ошибка", f"Ошибка обновления: {e}")

    tk.Button(
        top,
        text="Сохранить изменения",
        bg="#FF9800",
        fg="white",
        command=save,
    ).pack(pady=15)


def edit_player_dialog(tree_widget, reload_func):
    selected = tree_widget.selection()
    if not selected:
        messagebox.showwarning("Внимание", "Выберите игрока для редактирования!")
        return

    values = tree_widget.item(selected)["values"]
    record_id = values[0]

    top = tk.Toplevel(root)
    top.title(f"Редактировать игрока (ID: {record_id})")
    top.geometry("300x320")

    tk.Label(top, text="ФИО:").pack(anchor="w", padx=10, pady=(10, 0))
    e_name = tk.Entry(top)
    e_name.pack(fill="x", padx=10)
    e_name.insert(0, values[1])

    tk.Label(top, text="Амплуа:").pack(anchor="w", padx=10)
    e_pos = tk.Entry(top)
    e_pos.pack(fill="x", padx=10)
    e_pos.insert(0, values[2])

    tk.Label(top, text="Номер:").pack(anchor="w", padx=10)
    e_num = tk.Entry(top)
    e_num.pack(fill="x", padx=10)
    e_num.insert(0, values[3])

    tk.Label(top, text="ID команды:").pack(anchor="w", padx=10)
    e_team = tk.Entry(top)
    e_team.pack(fill="x", padx=10)
    e_team.insert(0, values[4])

    def save():
        try:
            cursor.execute(
                """UPDATE players
                   SET full_name = ?, position = ?, number = ?, team_id = ?
                   WHERE id = ?""",
                (
                    e_name.get(),
                    e_pos.get(),
                    int(e_num.get()),
                    int(e_team.get()),
                    record_id,
                ),
            )
            conn.commit()
            reload_func()
            top.destroy()
            messagebox.showinfo("Успех", "Данные игрока обновлены!")
        except Exception as e:
            messagebox.showerror("Ошибка", f"Ошибка обновления: {e}")

    tk.Button(
        top,
        text="Сохранить изменения",
        bg="#FF9800",
        fg="white",
        command=save,
    ).pack(pady=15)


def edit_match_dialog(tree_widget, reload_func):
    selected = tree_widget.selection()
    if not selected:
        messagebox.showwarning("Внимание", "Выберите матч для редактирования!")
        return

    values = tree_widget.item(selected)["values"]
    record_id = values[0]

    top = tk.Toplevel(root)
    top.title(f"Редактировать матч (ID: {record_id})")
    top.geometry("300x340")

    tk.Label(top, text="Дата (ДД.ММ.ГГГГ):").pack(
        anchor="w", padx=10, pady=(10, 0)
    )
    e_date = tk.Entry(top)
    e_date.pack(fill="x", padx=10)
    e_date.insert(0, values[1])

    tk.Label(top, text="Турнир:").pack(anchor="w", padx=10)
    e_tour = tk.Entry(top)
    e_tour.pack(fill="x", padx=10)
    e_tour.insert(0, values[2])

    tk.Label(top, text="ID хозяев:").pack(anchor="w", padx=10)
    e_home = tk.Entry(top)
    e_home.pack(fill="x", padx=10)
    e_home.insert(0, values[3])

    tk.Label(top, text="ID гостей:").pack(anchor="w", padx=10)
    e_away = tk.Entry(top)
    e_away.pack(fill="x", padx=10)
    e_away.insert(0, values[4])

    tk.Label(top, text="Счет:").pack(anchor="w", padx=10)
    e_score = tk.Entry(top)
    e_score.pack(fill="x", padx=10)
    e_score.insert(0, values[5])

    def save():
        try:
            cursor.execute(
                """UPDATE matches
                   SET match_date = ?, tournament = ?, home_team_id = ?, away_team_id = ?, score = ?
                   WHERE id = ?""",
                (
                    e_date.get(),
                    e_tour.get(),
                    int(e_home.get()),
                    int(e_away.get()),
                    e_score.get(),
                    record_id,
                ),
            )
            conn.commit()
            reload_func()
            top.destroy()
            messagebox.showinfo("Успех", "Данные матча обновлены!")
        except Exception as e:
            messagebox.showerror("Ошибка", f"Ошибка обновления: {e}")

    tk.Button(
        top,
        text="Сохранить изменения",
        bg="#FF9800",
        fg="white",
        command=save,
    ).pack(pady=15)


def edit_stadium_dialog(tree_widget, reload_func):
    selected = tree_widget.selection()
    if not selected:
        messagebox.showwarning(
            "Внимание", "Выберите стадион для редактирования!"
        )
        return

    values = tree_widget.item(selected)["values"]
    record_id = values[0]

    top = tk.Toplevel(root)
    top.title(f"Редактировать стадион (ID: {record_id})")
    top.geometry("300x280")

    tk.Label(top, text="Название:").pack(anchor="w", padx=10, pady=(10, 0))
    e_name = tk.Entry(top)
    e_name.pack(fill="x", padx=10)
    e_name.insert(0, values[1])

    tk.Label(top, text="Город:").pack(anchor="w", padx=10)
    e_city = tk.Entry(top)
    e_city.pack(fill="x", padx=10)
    e_city.insert(0, values[2])

    tk.Label(top, text="Вместимость:").pack(anchor="w", padx=10)
    e_cap = tk.Entry(top)
    e_cap.pack(fill="x", padx=10)
    e_cap.insert(0, values[3])

    def save():
        try:
            cursor.execute(
                """UPDATE stadiums
                   SET name = ?, city = ?, capacity = ?
                   WHERE id = ?""",
                (e_name.get(), e_city.get(), int(e_cap.get()), record_id),
            )
            conn.commit()
            reload_func()
            top.destroy()
            messagebox.showinfo("Успех", "Данные стадиона обновлены!")
        except Exception as e:
            messagebox.showerror("Ошибка", f"Ошибка обновления: {e}")

    tk.Button(
        top,
        text="Сохранить изменения",
        bg="#FF9800",
        fg="white",
        command=save,
    ).pack(pady=15)


def show_main_interface():
    clear_window()

    top_frame = tk.Frame(root, bg="#333", padx=10, pady=10)
    top_frame.pack(fill="x")

    info_text = f"Пользователь: {current_username} | Роль: {current_role}"
    if current_role != "Администратор":
        cursor.execute("SELECT name FROM teams WHERE id = ?", (current_team_id,))
        team_res = cursor.fetchone()
        team_name = team_res[0] if team_res else "Неизвестно"
        info_text += f" | Команда: {team_name} (ID: {current_team_id})"

    tk.Label(
        top_frame, text=info_text, bg="#333", fg="white", font=("Arial", 10)
    ).pack(side="left")
    tk.Button(
        top_frame,
        text="Выйти",
        command=show_login_screen,
        bg="#f44336",
        fg="white",
    ).pack(side="right")

    notebook = ttk.Notebook(root)
    notebook.pack(fill="both", expand=True, padx=10, pady=10)

    tab_teams = ttk.Frame(notebook)
    tab_players = ttk.Frame(notebook)
    tab_matches = ttk.Frame(notebook)
    tab_stadiums = ttk.Frame(notebook)
    tab_analytics = ttk.Frame(notebook)

    notebook.add(tab_teams, text="Команды")
    notebook.add(tab_players, text="Игроки")
    notebook.add(tab_matches, text="Матчи")
    notebook.add(tab_stadiums, text="Стадионы")
    notebook.add(tab_analytics, text="Аналитика и Запросы")

    setup_teams_tab(tab_teams)
    setup_players_tab(tab_players)
    setup_matches_tab(tab_matches)
    setup_stadiums_tab(tab_stadiums)
    setup_analytics_tab(tab_analytics)


def setup_teams_tab(parent):
    columns = ("ID", "Название", "Год основания", "Тренер", "ID Стадиона")
    tree = create_table_view(parent, columns)

    def load():
        for row in tree.get_children():
            tree.delete(row)
        if current_role == "Администратор":
            cursor.execute("SELECT * FROM teams")
        else:
            cursor.execute(
                "SELECT * FROM teams WHERE id = ?", (current_team_id,)
            )
        for row in cursor.fetchall():
            tree.insert("", "end", values=row)

    btn_frame = tk.Frame(parent)
    btn_frame.pack(fill="x", pady=5)
    tk.Button(btn_frame, text="Обновить", command=load).pack(
        side="left", padx=5
    )

    if current_role == "Администратор":
        tk.Button(
            btn_frame,
            text="Добавить команду",
            command=lambda: add_team_dialog(load),
            bg="#4CAF50",
            fg="white",
        ).pack(side="left", padx=5)
        tk.Button(
            btn_frame,
            text="Редактировать выбранную",
            command=lambda: edit_team_dialog(tree, load),
            bg="#FF9800",
            fg="white",
        ).pack(side="left", padx=5)
        tk.Button(
            btn_frame,
            text="Удалить выбранную",
            command=lambda: delete_record("teams", tree, load),
            bg="#f44336",
            fg="white",
        ).pack(side="left", padx=5)

    tk.Button(
        btn_frame,
        text="Экспорт в DOCX",
        command=lambda: export_table_to_docx(tree, "Список_команд"),
        bg="#2196F3",
        fg="white",
    ).pack(side="right", padx=5)

    load()


def setup_players_tab(parent):
    columns = ("ID", "ФИО", "Амплуа", "Номер", "ID Команды")
    tree = create_table_view(parent, columns)

    def load():
        for row in tree.get_children():
            tree.delete(row)
        if current_role == "Администратор":
            cursor.execute("SELECT * FROM players")
        else:
            cursor.execute(
                "SELECT * FROM players WHERE team_id = ?", (current_team_id,)
            )
        for row in cursor.fetchall():
            tree.insert("", "end", values=row)

    btn_frame = tk.Frame(parent)
    btn_frame.pack(fill="x", pady=5)
    tk.Button(btn_frame, text="Обновить", command=load).pack(
        side="left", padx=5
    )

    if current_role in ["Администратор", "Тренер"]:
        tk.Button(
            btn_frame,
            text="Добавить игрока",
            command=lambda: add_player_dialog(load),
            bg="#4CAF50",
            fg="white",
        ).pack(side="left", padx=5)
        if current_role == "Администратор":
            tk.Button(
                btn_frame,
                text="Редактировать выбранного",
                command=lambda: edit_player_dialog(tree, load),
                bg="#FF9800",
                fg="white",
            ).pack(side="left", padx=5)
        tk.Button(
            btn_frame,
            text="Удалить выбранного",
            command=lambda: delete_record("players", tree, load),
            bg="#f44336",
            fg="white",
        ).pack(side="left", padx=5)

    tk.Button(
        btn_frame,
        text="Экспорт в DOCX",
        command=lambda: export_table_to_docx(tree, "Список_игроков"),
        bg="#2196F3",
        fg="white",
    ).pack(side="right", padx=5)

    load()


def setup_matches_tab(parent):
    columns = ("ID", "Дата", "Турнир", "ID Хозяев", "ID Гостей", "Счет")
    tree = create_table_view(parent, columns)

    def load():
        for row in tree.get_children():
            tree.delete(row)
        if current_role == "Администратор":
            cursor.execute("SELECT * FROM matches")
        else:
            cursor.execute(
                "SELECT * FROM matches WHERE home_team_id = ? OR away_team_id = ?",
                (current_team_id, current_team_id),
            )
        for row in cursor.fetchall():
            tree.insert("", "end", values=row)

    btn_frame = tk.Frame(parent)
    btn_frame.pack(fill="x", pady=5)
    tk.Button(btn_frame, text="Обновить", command=load).pack(
        side="left", padx=5
    )

    if current_role == "Администратор":
        tk.Button(
            btn_frame,
            text="Добавить матч",
            command=lambda: add_match_dialog(load),
            bg="#4CAF50",
            fg="white",
        ).pack(side="left", padx=5)
        tk.Button(
            btn_frame,
            text="Редактировать выбранный",
            command=lambda: edit_match_dialog(tree, load),
            bg="#FF9800",
            fg="white",
        ).pack(side="left", padx=5)
        tk.Button(
            btn_frame,
            text="Удалить выбранный",
            command=lambda: delete_record("matches", tree, load),
            bg="#f44336",
            fg="white",
        ).pack(side="left", padx=5)
    elif current_role == "Тренер":
        tk.Button(
            btn_frame,
            text="Добавить матч с участием моей команды",
            command=lambda: add_match_dialog(load),
            bg="#4CAF50",
            fg="white",
        ).pack(side="left", padx=5)

    tk.Button(
        btn_frame,
        text="Экспорт в DOCX",
        command=lambda: export_table_to_docx(tree, "Список_матчей"),
        bg="#2196F3",
        fg="white",
    ).pack(side="right", padx=5)

    load()


def setup_stadiums_tab(parent):
    columns = ("ID", "Название", "Город", "Вместимость")
    tree = create_table_view(parent, columns)

    def load():
        for row in tree.get_children():
            tree.delete(row)
        cursor.execute("SELECT * FROM stadiums")
        for row in cursor.fetchall():
            tree.insert("", "end", values=row)

    btn_frame = tk.Frame(parent)
    btn_frame.pack(fill="x", pady=5)
    tk.Button(btn_frame, text="Обновить", command=load).pack(
        side="left", padx=5
    )

    if current_role == "Администратор":
        tk.Button(
            btn_frame,
            text="Добавить стадион",
            command=lambda: add_stadium_dialog(load),
            bg="#4CAF50",
            fg="white",
        ).pack(side="left", padx=5)
        tk.Button(
            btn_frame,
            text="Редактировать выбранный",
            command=lambda: edit_stadium_dialog(tree, load),
            bg="#FF9800",
            fg="white",
        ).pack(side="left", padx=5)
        tk.Button(
            btn_frame,
            text="Удалить выбранный",
            command=lambda: delete_record("stadiums", tree, load),
            bg="#f44336",
            fg="white",
        ).pack(side="left", padx=5)

    tk.Button(
        btn_frame,
        text="Экспорт в DOCX",
        command=lambda: export_table_to_docx(tree, "Список_стадионов"),
        bg="#2196F3",
        fg="white",
    ).pack(side="right", padx=5)

    load()


def setup_analytics_tab(parent):
    frame_top = tk.Frame(parent)
    frame_top.pack(fill="both", expand=True, padx=5, pady=5)

    text_area = tk.Text(frame_top, wrap="word", font=("Courier New", 10))
    scrollbar = ttk.Scrollbar(
        frame_top, orient="vertical", command=text_area.yview
    )
    text_area.configure(yscrollcommand=scrollbar.set)

    text_area.pack(side="left", fill="both", expand=True)
    scrollbar.pack(side="right", fill="y")

    def run_queries():
        text_area.delete("1.0", tk.END)

        text_area.insert(tk.END, "=" * 70 + "\n")
        text_area.insert(tk.END, " 1. ТРЕНЕРЫ И ИХ ИГРОКИ:\n")
        text_area.insert(tk.END, "=" * 70 + "\n")

        cursor.execute("""
            SELECT t.name AS team_name, t.head_coach, p.full_name, p.position, p.number
            FROM teams t
            LEFT JOIN players p ON t.id = p.team_id
            ORDER BY t.name, p.number
        """)
        rows = cursor.fetchall()

        current_team = ""
        if not rows:
            text_area.insert(tk.END, "Данные отсутствуют.\n")

        for team_name, coach, player_name, position, number in rows:
            if team_name != current_team:
                current_team = team_name
                text_area.insert(
                    tk.END,
                    f"\nКлуб: «{team_name}» | Главный тренер: {coach}\n",
                )
                text_area.insert(tk.END, "Состав команды:\n")

            if player_name:
                text_area.insert(
                    tk.END, f"   • №{number} | {player_name} ({position})\n"
                )
            else:
                text_area.insert(tk.END, "   • (В команде пока нет игроков)\n")

        text_area.insert(tk.END, "\n" + "=" * 70 + "\n")
        text_area.insert(tk.END, " 2. СТАТИСТИКА КОМАНД И СТАДИОНЫ:\n")
        text_area.insert(tk.END, "=" * 70 + "\n")

        cursor.execute("""
            SELECT t.name, t.head_coach, COALESCE(s.name, 'Без стадиона'), COUNT(p.id)
            FROM teams t
            LEFT JOIN stadiums s ON t.stadium_id = s.id
            LEFT JOIN players p ON t.id = p.team_id
            GROUP BY t.id, t.name
        """)
        for name, coach, stadium, player_count in cursor.fetchall():
            text_area.insert(
                tk.END, f"Клуб: «{name}» | Тренер: {coach}\n"
            )
            text_area.insert(tk.END, f"    - Стадион: {stadium}\n")
            text_area.insert(
                tk.END, f"    - Игроков в заявке: {player_count}\n"
            )
            text_area.insert(tk.END, "-" * 55 + "\n")

        text_area.insert(tk.END, "\n" + "=" * 70 + "\n")
        text_area.insert(tk.END, " 3. КАЛЕНДАРЬ И РЕЗУЛЬТАТЫ МАТЧЕЙ:\n")
        text_area.insert(tk.END, "=" * 70 + "\n")

        cursor.execute("""
            SELECT m.match_date, m.tournament, th.name, ta.name, m.score
            FROM matches m
            JOIN teams th ON m.home_team_id = th.id
            JOIN teams ta ON m.away_team_id = ta.id
        """)
        matches = cursor.fetchall()
        if not matches:
            text_area.insert(tk.END, "Матчи пока не добавлены.\n")
        for match_date, tournament, home_team, away_team, score in matches:
            text_area.insert(
                tk.END,
                f"[{match_date}] ({tournament}) {home_team} vs {away_team} — Счёт: {score}\n",
            )

    def export_analytics_docx():
        report_text = text_area.get("1.0", tk.END).strip()
        if not report_text:
            messagebox.showwarning(
                "Внимание", "Отчёт пуст, нечего экспортировать!"
            )
            return

        file_path = filedialog.asksaveasfilename(
            defaultextension=".docx",
            filetypes=[("Документ Word", "*.docx")],
            initialfile="Аналитический_отчет.docx",
            title="Сохранить отчёт в DOCX",
        )
        if not file_path:
            return

        try:
            doc = Document()
            doc.add_heading("Аналитический отчёт по футбольной базе данных", level=1)
            for line in report_text.splitlines():
                doc.add_paragraph(line)
            doc.save(file_path)
            messagebox.showinfo(
                "Успех", f"Отчёт успешно сохранён:\n{file_path}"
            )
        except Exception as e:
            messagebox.showerror("Ошибка", f"Не удалось сохранить отчёт: {e}")

    btn_frame = tk.Frame(parent)
    btn_frame.pack(fill="x", pady=5)
    tk.Button(
        btn_frame,
        text="Обновить отчёты",
        bg="#2196F3",
        fg="white",
        font=("Arial", 10, "bold"),
        command=run_queries,
    ).pack(side="left", padx=5)
    tk.Button(
        btn_frame,
        text="Экспорт отчёта в DOCX",
        bg="#4CAF50",
        fg="white",
        font=("Arial", 10, "bold"),
        command=export_analytics_docx,
    ).pack(side="right", padx=5)

    run_queries()


if __name__ == "__main__":
    root = tk.Tk()
    root.title("Футбольная база данных")
    root.geometry("950x700")
    show_login_screen()
    root.mainloop()
