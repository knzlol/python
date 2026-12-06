import json
import os
import random
import tkinter as tk
from tkinter import messagebox, ttk

# Пытаемся импортировать matplotlib для графиков
try:
    import matplotlib.pyplot as plt
    from matplotlib.backends.backend_tkagg import FigureCanvasTkAgg
    HAS_MATPLOTLIB = True
except ImportError:
    HAS_MATPLOTLIB = False

DB_FILE = "quiz_data.json"

# ==========================================
# 1. ОБНОВЛЕННАЯ БАЗА ДАННЫХ (Уникальные вопросы для всех сложностей)
# ==========================================
QUESTIONS_DB = {
    "История": {
        "легкий": [
            {"type": "single", "question": "В каком году Юрий Гагарин полетел в космос?", "options": ["1957", "1961", "1969", "1975"], "answer": "1961"},
            {"type": "boolean", "question": "Первая мировая война началась в 1914 году?", "options": ["True", "False"], "answer": "True"},
            {"type": "single", "question": "Кто был первым президентом США?", "options": ["Линкольн", "Вашингтон", "Джефферсон", "Рузвельт"], "answer": "Вашингтон"},
            {"type": "text", "question": "В каком веке произошло Крещение Руси? (Напишите числом, например: 10)", "answer": "988"},
            {"type": "boolean", "question": "Строительство Великой Китайской стены началось в XXI веке?", "options": ["True", "False"], "answer": "False"}
        ],
        "средний": [
            {"type": "text", "question": "Как звали первого царя из династии Романовых? (Имя)", "answer": "Михаил"},
            {"type": "multiple", "question": "Какие из этих стран входили в антигитлеровскую коалицию?", "options": ["СССР", "Италия", "США", "Япония"], "answer": ["СССР", "США"]},
            {"type": "single", "question": "В каком году пала Византийская империя?", "options": ["1453", "1353", "1492", "1204"], "answer": "1453"},
            {"type": "boolean", "question": "Правление императора Петра I продолжалось более 40 лет?", "options": ["True", "False"], "answer": "True"},
            {"type": "multiple", "question": "Какие из этих исторических деятелей жили в XIX веке?", "options": ["Наполеон Бонапарт", "Авраам Линкольн", "Карл Великий", "Иван Грозный"], "answer": ["Наполеон Бонапарт", "Авраам Линкольн"]}
        ],
        "сложный": [
            {"type": "single", "question": "В каком году произошло Ледовое побоище?", "options": ["1240", "1242", "1380", "1480"], "answer": "1242"},
            {"type": "text", "question": "Назовите фамилию английского короля, подписавшего Великую хартию вольностей в 1215 году:", "answer": "Безземельный"},
            {"type": "multiple", "question": "Выберите битвы, произошедшие во время Столетней войны:", "options": ["Битва при Креси", "Битва при Азенкуре", "Битва при Ватерлоо", "Грюнвальдская битва"], "answer": ["Битва при Креси", "Битва при Азенкуре"]},
            {"type": "boolean", "question": "Кодекс Хаммурапи — один из древнейших дошедших до нас сводов законов — был создан в Вавилоне?", "options": ["True", "False"], "answer": "True"},
            {"type": "single", "question": "Кто был лидером якобинцев во время Великой французской революции?", "options": ["Дантон", "Робеспьер", "Марат", "Мирабо"], "answer": "Робеспьер"}
        ]
    },
    "Наука": {
        "легкий": [
            {"type": "single", "question": "Какая планета третья от Солнца?", "options": ["Венера", "Марс", "Земля", "Меркурий"], "answer": "Земля"},
            {"type": "boolean", "question": "Вода кипит при 100 градусах Цельсия при нормальном давлении?", "options": ["True", "False"], "answer": "True"},
            {"type": "single", "question": "Какой газ необходим человеку для дыхания?", "options": ["Азот", "Кислород", "Углекислый газ", "Водород"], "answer": "Кислород"},
            {"type": "text", "question": "Сколько планет в Солнечной системе (после исключения Плутона)?", "answer": "8"},
            {"type": "boolean", "question": "Луна светится собственным видимым светом?", "options": ["True", "False"], "answer": "False"}
        ],
        "средний": [
            {"type": "text", "question": "Каким химическим символом обозначается золото?", "answer": "Au"},
            {"type": "multiple", "question": "Выберите благородные (инертные) газы:", "options": ["Кислород", "Гелий", "Азот", "Неон"], "answer": ["Гелий", "Неон"]},
            {"type": "single", "question": "Какая планета Солнечной системы самая горячая?", "options": ["Меркурий", "Венера", "Марс", "Юпитер"], "answer": "Венера"},
            {"type": "boolean", "question": "Скорость звука в воде выше, чем в воздухе?", "options": ["True", "False"], "answer": "True"},
            {"type": "multiple", "question": "Какие из этих органов относятся к выделительной системе человека?", "options": ["Почки", "Легкие (вывод CO2)", "Сердце", "Селезенка"], "answer": ["Почки", "Легкие (вывод CO2)"]}
        ],
        "сложный": [
            {"type": "single", "question": "Чему равна скорость света в вакууме (приблизительно)?", "options": ["300 000 км/с", "150 000 км/с", "30 000 км/с", "3 000 км/с"], "answer": "300 000 км/с"},
            {"type": "text", "question": "Как называется элементарная частица, переносчик электромагнитного взаимодействия?", "answer": "Фотон"},
            {"type": "multiple", "question": "Какие из этих элементарных частиц относятся к лептонам?", "options": ["Электрон", "Нейтрино", "Протон", "Нейтрон"], "answer": ["Электрон", "Нейтрино"]},
            {"type": "boolean", "question": "Согласно ОТО Эйнштейна, гравитация — это не сила, а геометрический эффект искривления пространства-времени?", "options": ["True", "False"], "answer": "True"},
            {"type": "single", "question": "Какое из этих созвездий содержит в себе звезду Полярная?", "options": ["Большая Медведица", "Малая Медведица", "Орион", "Кассиопея"], "answer": "Малая Медведица"}
        ]
    },
    "Кино": {
        "легкий": [
            {"type": "single", "question": "Кто режиссер фильма 'Титаник'?", "options": ["Спилберг", "Кэмерон", "Нолан", "Тарантино"], "answer": "Кэмерон"},
            {"type": "boolean", "question": "Шрек — это огромный синий огр?", "options": ["True", "False"], "answer": "False"},
            {"type": "single", "question": "Какого цвета таблетку выбрал Нео в фильме 'Матрица', чтобы узнать правду?", "options": ["Синий", "Красный", "Зеленый", "Желтый"], "answer": "Красный"},
            {"type": "text", "question": "Как зовут главного героя-археолога из серии приключенческих фильмов режиссера Джорджа Лукаса? (Имя)", "answer": "Индиана"},
            {"type": "boolean", "question": "В мультфильме 'Король Лев' главного героя зовут Симба?", "options": ["True", "False"], "answer": "True"}
        ],
        "средний": [
            {"type": "text", "question": "Как зовут главного героя серии фильмов 'Матрица'?", "answer": "Нео"},
            {"type": "multiple", "question": "Какие из этих актеров играли Бэтмена в кино?", "options": ["Кристиан Бэйл", "Брэд Питт", "Бен Аффлек", "Том Круз"], "answer": ["Кристиан Бэйл", "Бен Аффлек"]},
            {"type": "single", "question": "Какая кинолента получила премию 'Оскар' за лучший фильм в 2020 году, став первым фильмом не на английском языке, завоевавшим эту награду?", "options": ["Паразиты", "1917", "Джокер", "Однажды в… Голливуде"], "answer": "Паразиты"},
            {"type": "boolean", "question": "Актёр Леонардо Ди Каприо получил свой первый 'Оскар' за роль в фильме 'Волк с Уолл-стрит'?", "options": ["True", "False"], "answer": "False"},
            {"type": "multiple", "question": "Какие из этих фильмов срежиссировал Кристофер Нолан?", "options": ["Начало", "Интерстеллар", "Криминальное чтиво", "Бойцовский клуб"], "answer": ["Начало", "Интерстеллар"]}
        ],
        "сложный": [
            {"type": "single", "question": "В каком году вышел первый фильм 'Звёздные войны'?", "options": ["1975", "1977", "1980", "1983"], "answer": "1977"},
            {"type": "text", "question": "Напишите фамилию режиссера культового фильма 'Сияние' (1980):", "answer": "Кубрик"},
            {"type": "multiple", "question": "В каких из этих фильмов одну из главных ролей исполняет Том Харди?", "options": ["Начало", "Безумный Макс: Дорога ярости", "Выживший", "Остров проклятых"], "answer": ["Начало", "Безумный Макс: Дорога ярости", "Выживший"]},
            {"type": "boolean", "question": "Фильм 'Гражданин Кейн' Орсона Уэллса долгое время удерживал статус величайшего фильма всех времён по версии критиков?", "options": ["True", "False"], "answer": "True"},
            {"type": "single", "question": "Как называется вымышленный город, в котором происходят события фильма 'Тёмный рыцарь'?", "options": ["Метрополис", "Готэм", "Стар-Сити", "Централ-Сити"], "answer": "Готэм"}
        ]
    }
}


def load_user_data():
    if not os.path.exists(DB_FILE):
        return {}
    with open(DB_FILE, "r", encoding="utf-8") as f:
        return json.load(f)

def save_user_data(data):
    with open(DB_FILE, "w", encoding="utf-8") as f:
        json.dump(data, f, ensure_ascii=False, indent=4)

# ==========================================
# 3. ГЛАВНЫЙ КЛАСС ПРИЛОЖЕНИЯ
# ==========================================
class QuizApplication(tk.Tk):
    def __init__(self):
        super().__init__()
        self.title("Многофункциональная Викторина")
        self.geometry("750x650")
        self.configure(bg="#f0f0f0")
        
        self.current_user = None
        self.user_db = load_user_data()
        
        # Переменные игровой сессии
        self.game_questions = []
        self.current_q_index = 0
        self.score = 0
        self.lives = 3
        self.timer_seconds = 0
        self.timer_job = None
        self.is_bonus = False
        self.category_stats = {cat: 0 for cat in QUESTIONS_DB.keys()}
        
        # Контейнер для экранов
        self.container = tk.Frame(self, bg="#f0f0f0")
        self.container.pack(fill="both", expand=True, padx=20, pady=20)
        
        self.show_auth_screen()

    def clear_container(self):
        if self.timer_job:
            self.after_cancel(self.timer_job)
            self.timer_job = None
        for widget in self.container.winfo_children():
            widget.destroy()

    # ------------------------------------------
    # ЭКРАН 1: АВТОРИЗАЦИЯ / РЕГИСТРАЦИЯ
    # ------------------------------------------
    def show_auth_screen(self):
        self.clear_container()
        
        lbl_title = tk.Label(self.container, text="Вход в систему викторины", font=("Arial", 18, "bold"), bg="#f0f0f0")
        lbl_title.pack(pady=20)
        
        lbl_user = tk.Label(self.container, text="Введите имя пользователя:", font=("Arial", 12), bg="#f0f0f0")
        lbl_user.pack(pady=5)
        
        entry_user = tk.Entry(self.container, font=("Arial", 12), width=25)
        entry_user.pack(pady=5)
        entry_user.focus()
        
        def login():
            username = entry_user.get().strip()
            if not username:
                messagebox.showwarning("Ошибка", "Имя не может быть пустым!")
                return
            
            self.current_user = username
            if username not in self.user_db:
                # Регистрация нового
                self.user_db[username] = {"history": [], "total_score": 0}
                save_user_data(self.user_db)
                messagebox.showinfo("Регистрация", f"Создан новый профиль для: {username}")
            else:
                messagebox.showinfo("Вход", f"Добро пожаловать назад, {username}!")
                
            self.show_main_menu()

        btn_login = tk.Button(self.container, text="Войти / Зарегистрироваться", font=("Arial", 12), command=login, bg="#4CAF50", fg="white", padx=10, pady=5)
        btn_login.pack(pady=20)

    # ------------------------------------------
    # ЭКРАН 2: ГЛАВНОЕ МЕНЮ
    # ------------------------------------------
    def show_main_menu(self):
        self.clear_container()
        
        lbl_welcome = tk.Label(self.container, text=f"Игрок: {self.current_user}", font=("Arial", 14, "italic"), bg="#f0f0f0")
        lbl_welcome.pack(anchor="nw")
        
        lbl_title = tk.Label(self.container, text="Настройки игры", font=("Arial", 18, "bold"), bg="#f0f0f0")
        lbl_title.pack(pady=15)
        
        # Выбор категории
        tk.Label(self.container, text="Выберите категорию:", font=("Arial", 11, "bold"), bg="#f0f0f0").pack(pady=5)
        cat_var = tk.StringVar(value=list(QUESTIONS_DB.keys())[0])
        cat_combo = ttk.Combobox(self.container, textvariable=cat_var, values=list(QUESTIONS_DB.keys()), state="readonly", font=("Arial", 11))
        cat_combo.pack(pady=5)
        
        # Выбор сложности
        tk.Label(self.container, text="Выберите сложность:", font=("Arial", 11, "bold"), bg="#f0f0f0").pack(pady=5)
        diff_var = tk.StringVar(value="легкий")
        diff_combo = ttk.Combobox(self.container, textvariable=diff_var, values=["легкий", "средний", "сложный"], state="readonly", font=("Arial", 11))
        diff_combo.pack(pady=5)
        
        def start_game():
            self.setup_game(cat_var.get(), diff_var.get())

        btn_start = tk.Button(self.container, text="ПОЕХАЛИ!", font=("Arial", 14, "bold"), command=start_game, bg="#2196F3", fg="white", width=15, pady=5)
        btn_start.pack(pady=25)
        
        # Таблица рекордов (Топ-5)
        tk.Label(self.container, text="🏆 ТОП-5 ЛУЧШИХ ИГРОКОВ 🏆", font=("Arial", 12, "bold"), bg="#f0f0f0").pack(pady=10)
        
        # Сортируем пользователей по total_score
        sorted_users = sorted(self.user_db.items(), key=lambda x: x[1].get("total_score", 0), reverse=True)[:5]
        
        frame_leaders = tk.Frame(self.container, bg="white", bd=1, relief="solid")
        frame_leaders.pack(fill="x", padx=40, pady=5)
        
        if not sorted_users:
            tk.Label(frame_leaders, text="Рекордов пока нет. Будь первым!", bg="white").pack(pady=5)
        else:
            for idx, (user, data) in enumerate(sorted_users, 1):
                tk.Label(frame_leaders, text=f"{idx}. {user} — {data.get('total_score', 0)} очков", font=("Arial", 11), bg="white").pack(anchor="w", padx=20, pady=2)

    # ------------------------------------------
    # 3. ПОДГОТОВКА ИГРЫ
    # ------------------------------------------
    def setup_game(self, category, difficulty):
        # Берем вопросы из выбранной категории и сложности
        pool = QUESTIONS_DB[category][difficulty]
        
        # ТЗ требует по 5 вопросов. Если в пуле меньше, добираем из других сложностей этой категории
        self.game_questions = list(pool)
        if len(self.game_questions) < 5:
            for diff in ["легкий", "средний", "сложный"]:
                if diff != difficulty:
                    self.game_questions.extend(QUESTIONS_DB[category][diff])
        
        random.shuffle(self.game_questions)
        self.game_questions = self.game_questions[:5] # Строго 5 вопросов по ТЗ
        
        self.current_q_index = 0
        self.score = 0
        self.lives = 3
        self.current_difficulty = difficulty
        self.current_category = category
        self.category_stats = {cat: 0 for cat in QUESTIONS_DB.keys()}
        
        # Время на вопрос зависит от сложности (ТЗ: уменьшается с повышением сложности)
        if difficulty == "легкий": self.max_time = 30
        elif difficulty == "средний": self.max_time = 20
        else: self.max_time = 15
            
        self.show_quiz_screen()

    # ------------------------------------------
    # ЭКРАН 3: ИГРОВОЙ ПРОЦЕСС
    # ------------------------------------------
    def show_quiz_screen(self):
        self.clear_container()
        
        if self.current_q_index >= len(self.game_questions) or self.lives <= 0:
            self.finish_quiz()
            return
            
        q_data = self.game_questions[self.current_q_index]
        
        # Шанс 20% на бонусный вопрос (Удвоение баллов по ТЗ)
        self.is_bonus = random.random() < 0.25 
        
        # --- Верхняя панель: Инфо, Жизни, Таймер ---
        frame_top = tk.Frame(self.container, bg="#f0f0f0")
        frame_top.pack(fill="x", pady=5)
        
        lbl_lives = tk.Label(frame_top, text=f"❤️ Жизни: {self.lives}", font=("Arial", 12, "bold"), fg="red", bg="#f0f0f0")
        lbl_lives.pack(side="left")
        
        self.lbl_timer = tk.Label(frame_top, text=f"⏱️ Время: {self.max_time}", font=("Arial", 12, "bold"), fg="blue", bg="#f0f0f0")
        self.lbl_timer.pack(side="right")
        
        # Прогресс-бар вопросов
        self.progress = ttk.Progressbar(self.container, orient="horizontal", length=100, mode="determinate")
        self.progress.pack(fill="x", pady=5)
        self.progress['value'] = (self.current_q_index / len(self.game_questions)) * 100
        
        if self.is_bonus:
            lbl_bonus = tk.Label(self.container, text="🔥 БОНУСНЫЙ ВОПРОС! БАЛЛЫ УДВАИВАЮТСЯ! 🔥", font=("Arial", 11, "bold"), fg="orange", bg="#f0f0f0")
            lbl_bonus.pack(pady=2)

        # Текст вопроса
        lbl_q = tk.Label(self.container, text=f"Вопрос {self.current_q_index+1}: {q_data['question']}", font=("Arial", 13, "bold"), wraplength=650, justify="center", bg="#f0f0f0")
        lbl_q.pack(pady=15)
        
        # Контейнер для динамических виджетов ответов
        self.frame_answers = tk.Frame(self.container, bg="#f0f0f0")
        self.frame_answers.pack(fill="both", expand=True, pady=10)
        
        self.setup_input_widgets(q_data)
        
        # Панель подсказок (ТЗ пункт 3)
        frame_hints = tk.LabelFrame(self.container, text=" Подсказки ", font=("Arial", 10, "italic"), bg="#f0f0f0")
        frame_hints.pack(fill="x", pady=10)
        
        self.btn_50 = tk.Button(frame_hints, text="50/50 (Убрать 2 неверных)", command=self.use_hint_50)
        self.btn_50.pack(side="left", padx=20, pady=5)
        
        self.btn_skip = tk.Button(frame_hints, text="Пропустить вопрос (-1 жизнь)", command=self.use_hint_skip)
        self.btn_skip.pack(side="right", padx=20, pady=5)
        if q_data['type'] not in ['single', 'multiple']:
            self.btn_50.config(state="disabled") # 50/50 доступно только где есть варианты
            
        # Кнопка Ответить
        self.btn_submit = tk.Button(self.container, text="Ответить", font=("Arial", 12, "bold"), bg="#4CAF50", fg="white", width=15, command=self.check_answer)
        self.btn_submit.pack(pady=10)
        
        # Запуск таймера
        self.timer_seconds = self.max_time
        self.run_timer()

    # ------------------------------------------
    # ДИНАМИЧЕСКИЕ ВИДЖЕТЫ ПОД ТИП ВОПРОСА
    # ------------------------------------------
    def setup_input_widgets(self, q_data):
        self.ans_widgets = []
        
        # ТИП 1: Одиночный выбор (Радиокнопки)
        if q_data["type"] == "single":
            self.var_single = tk.StringVar()
            for opt in q_data["options"]:
                r = tk.Radiobutton(self.frame_answers, text=opt, variable=self.var_single, value=opt, font=("Arial", 11), bg="#f0f0f0", anchor="w")
                r.pack(fill="x", padx=50, pady=3)
                self.ans_widgets.append(r)
                
        # ТИП 2: Множественный выбор (Чекбоксы)
        elif q_data["type"] == "multiple":
            self.vars_multiple = {}
            for opt in q_data["options"]:
                var = tk.BooleanVar()
                self.vars_multiple[opt] = var
                c = tk.Checkbutton(self.frame_answers, text=opt, variable=var, font=("Arial", 11), bg="#f0f0f0", anchor="w")
                c.pack(fill="x", padx=50, pady=3)
                self.ans_widgets.append(c)
                
        # ТИП 3: Открытый вопрос (Ввод текста)
        elif q_data["type"] == "text":
            tk.Label(self.frame_answers, text="Введите ответ:", font=("Arial", 11), bg="#f0f0f0").pack(pady=5)
            self.entry_text = tk.Entry(self.frame_answers, font=("Arial", 12), width=30)
            self.entry_text.pack(pady=5)
            self.entry_text.focus()
            
        # ТИП 4: Верно/Неверно
        elif q_data["type"] == "boolean":
            self.var_bool = tk.StringVar()
            r1 = tk.Radiobutton(self.frame_answers, text="👍 ВЕРНО", variable=self.var_bool, value="True", font=("Arial", 12), bg="#f0f0f0")
            r2 = tk.Radiobutton(self.frame_answers, text="👎 НЕВЕРНО", variable=self.var_bool, value="False", font=("Arial", 12), bg="#f0f0f0")
            r1.pack(pady=10)
            r2.pack(pady=10)

    # ------------------------------------------
    # ТАЙМЕР
    # ------------------------------------------
    def run_timer(self):
        if self.timer_seconds > 0:
            self.timer_seconds -= 1
            self.lbl_timer.config(text=f"⏱️ Время: {self.timer_seconds}")
            self.timer_job = self.after(1000, self.run_timer)
        else:
            # Время вышло
            self.flash_feedback(False)
            messagebox.showinfo("Время вышло!", "Вы не успели ответить на вопрос.")
            self.lives -= 1
            self.current_q_index += 1
            self.show_quiz_screen()

    # ------------------------------------------
    # ПОДСКАЗКИ
    # ------------------------------------------
    def use_hint_50(self):
        q_data = self.game_questions[self.current_q_index]
        correct = q_data["answer"]
        
        # Находим неверные варианты
        if q_data["type"] == "single":
            wrong_opts = [w for w in self.ans_widgets if w.cget("text") != correct]
            # Убираем любые 2 случайных неверных
            if len(wrong_opts) >= 2:
                to_remove = random.sample(wrong_opts, 2)
                for r_btn in to_remove:
                    r_btn.pack_forget()
        elif q_data["type"] == "multiple":
            wrong_opts = [w for w in self.ans_widgets if w.cget("text") not in correct]
            if len(wrong_opts) >= 2:
                to_remove = random.sample(wrong_opts, 2)
                for c_btn in to_remove:
                    c_btn.pack_forget()
                    
        self.btn_50.config(state="disabled")

    def use_hint_skip(self):
        self.btn_skip.config(state="disabled")
        self.lives -= 1
        self.current_q_index += 1
        self.show_quiz_screen()

    # ------------------------------------------
    # ПРОВЕРКА ОТВЕТА И АНИМАЦИЯ (Индикация цвета)
    # ------------------------------------------
    def check_answer(self):
        if self.timer_job:
            self.after_cancel(self.timer_job)
            self.timer_job = None
            
        q_data = self.game_questions[self.current_q_index]
        is_correct = False
        
        # Логика сбора ответа в зависимости от типа
        if q_data["type"] == "single":
            user_ans = self.var_single.get()
            is_correct = (user_ans == q_data["answer"])
        elif q_data["type"] == "boolean":
            user_ans = self.var_bool.get()
            is_correct = (user_ans == q_data["answer"])
        elif q_data["type"] == "text":
            user_ans = self.entry_text.get().strip().lower()
            is_correct = (user_ans == q_data["answer"].lower())
        elif q_data["type"] == "multiple":
            user_ans = [opt for opt, var in self.vars_multiple.items() if var.get()]
            is_correct = (sorted(user_ans) == sorted(q_data["answer"]))

        # Начисление баллов по ТЗ (1, 2, 3 за сложность соответственно)
        points_map = {"легкий": 1, "средний": 2, "сложный": 3}
        base_points = points_map.get(self.current_difficulty, 1)
        
        if is_correct:
            added_score = base_points * 2 if self.is_bonus else base_points
            self.score += added_score
            self.category_stats[self.current_category] += added_score
            self.flash_feedback(True)
        else:
            self.lives -= 1
            self.flash_feedback(False)
            
        # Задержка на просмотр анимации цвета перед следующим вопросом
        self.after(800, self.next_question)

    def flash_feedback(self, correct):
        # Визуальная индикация правильного/неправильного ответа (ТЗ пункт 2)
        color = "#81C784" if correct else "#E57373" # Мягкий зеленый или красный
        self.frame_answers.configure(bg=color)
        for widget in self.frame_answers.winfo_children():
            if isinstance(widget, (tk.Label, tk.Radiobutton, tk.Checkbutton)):
                widget.configure(bg=color)

    def next_question(self):
        self.current_q_index += 1
        self.show_quiz_screen()

    # ------------------------------------------
    # ЭКРАН 4: РЕЗУЛЬТАТЫ И АНАЛИТИКА
    # ------------------------------------------
    def finish_quiz(self):
        self.clear_container()
        
        # Сохранение результатов в глобальный профиль
        self.user_db[self.current_user]["total_score"] += self.score
        # Добавим лог текущей сессии для аналитики
        self.user_db[self.current_user]["history"].append({
            "category": self.current_category,
            "difficulty": self.current_difficulty,
            "score_gained": self.score,
            "stats_by_cat": self.category_stats
        })
        save_user_data(self.user_db)
        
        lbl_fin = tk.Label(self.container, text="Викторина Завершена!", font=("Arial", 18, "bold"), fg="#2196F3", bg="#f0f0f0")
        lbl_fin.pack(pady=10)
        
        lbl_score = tk.Label(self.container, text=f"Вы набрали: {self.score} очков", font=("Arial", 14, "bold"), bg="#f0f0f0")
        lbl_score.pack(pady=5)
        
        # Блок отрисовки графиков статистики (Пункт 2 ТЗ)
        if HAS_MATPLOTLIB:
            self.draw_statistics_chart()
        else:
            # Фолбэк, если библиотеки нет
            frame_text_stats = tk.Frame(self.container, bg="white", bd=1, relief="solid")
            frame_text_stats.pack(fill="both", expand=True, pady=10)
            tk.Label(frame_text_stats, text="Статистика по темам за этот раунд:", font=("Arial", 12, "bold"), bg="white").pack(pady=5)
            for cat, val in self.category_stats.items():
                tk.Label(frame_text_stats, text=f"• {cat}: {val} очк.", font=("Arial", 11), bg="white").pack(pady=2)

        btn_menu = tk.Button(self.container, text="В главное меню", font=("Arial", 12, "bold"), bg="#9E9E9E", fg="white", command=self.show_main_menu)
        btn_menu.pack(pady=15)

    def draw_statistics_chart(self):
        categories = list(QUESTIONS_DB.keys())
        scores = [0] * len(categories)
        
        history = self.user_db[self.current_user].get("history", [])
        for session in history:
            for cat, val in session.get("stats_by_cat", {}).items():
                if cat in categories:
                    idx = categories.index(cat)
                    scores[idx] += val
                    
        fig, ax = plt.subplots(figsize=(5, 3))
        colors = ['#FF9800', '#4CAF50', '#00BCD4']
        ax.bar(categories, scores, color=colors[:len(categories)])
        ax.set_ylabel('Всего набрано очков')
        ax.set_title('Ваша аналитика результатов по темам')
        
        ax.spines['top'].set_visible(False)
        ax.spines['right'].set_visible(False)
        
        canvas = FigureCanvasTkAgg(fig, master=self.container)
        canvas.draw()
        canvas.get_tk_widget().pack(fill="both", expand=True, pady=10)


if __name__ == "__main__":
    app = QuizApplication()
    app.mainloop()
