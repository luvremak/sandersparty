# minigames.py

import tkinter as tk
import random
import subprocess
import os
import webbrowser
from continents import europa


_POPUP_CONFIG = {
    "quiz": (
        "EURO_QUIZ.EXE", "900x450", "#001100", "#00FF00",
        europa.QUIZ_TEXT
    ),
    "sumo": (
        "JAPAN_SUMO_BET.EXE", "800x600", "#220000", "#FFAA00",
        """
=========================================================
[СЕКРЕТНИЙ КАНАЛ ЗВ'ЯЗКУ: ТОКІО, ХАРУ БАСЬО, ДЕНЬ 14]
=========================================================

УВАГА ОПЕРАТИВНИКАМ! 
Необхідно зробити ставки на 19 поєдинків поточного 
турніру із сумо.

СИСТЕМА РЕЗУЛЬТАТІВ ТА ШТРАФІВ (за кількістю вгаданих):
• 15-19: ПІДЬОТ. Прохідний бал набрано.
• 11-14: ШТРАФ - Заспівати аніме-опенінг.
• 6-10:  ШТРАФ - Великий Кампай (всі п'ють штрафну).
• 1-5:   ШТРАФ - Симуляція матчу сумо (2 борці + 1 суддя).

[ПРИЙОМ СТАВОК ВІДКРИТО. ФІКСУЄМ РЕЗУЛЬТАТИ]

У головному терміналі введіть кількість вгаданих 
матчів (число від 1 до 19).
        """
    ),
    "africa": (
        "SHAMAN_BREW_ANALYSIS.EXE", "800x450", "#1a3300", "#aaff00",
        """
=========================================================
[БІОХІМІЧНИЙ АНАЛІЗ: ПРОТОКОЛ "АФРИКА"]
=========================================================

Для дешифровки цього континенту потрібен допуск 
через біометричний аналіз місцевих рідин.

ЗАВДАННЯ:
1. Оперативник закриває очі.
2. Подаються зразки "Шаманського замісу".
3. Оперативник повинен на смак розкласти зілля на 
   базові хімічні компоненти.

Якщо аналіз успішний — Генерал видасть пароль доступу.

Отриманий від Генерала пароль введіть у головний термінал.
        """
    ),
    "murica": (
        "OPERATION_BLIND_EAGLE.EXE", "800x500", "#000033", "#00FFFF",
        """
=========================================================
[ПРОТОКОЛ "СЛІПИЙ ОРЕЛ": РОЗВІДКА ПІВНІЧНОЇ АМЕРИКИ]
=========================================================

УВАГА! Дані по 4 ключових локаціях США було зашифровано.

ЗАВДАННЯ ДЛЯ ОПЕРАТИВНИКІВ:
1. Команда ділиться на 4 пари (Навігатор + Художник).
2. Кожен Навігатор отримує від Генерала назву ОДНІЄЇ 
   відомої пам'ятки Північної Америки.
3. Художник малює її ТІЛЬКИ за голосовими вказівками.
   ПРАВИЛО: Навігатору СУВОРО ЗАБОРОНЕНО називати 
   сам об'єкт або використовувати прямі асоціації!

Коли 4 різні малюнки будуть готові, команда має 
колективно розпізнати ВСІ ЧОТИРИ локації. 
Якщо аналіз вірний — Генерал видасть пароль від континенту.
        """
    ),
    "south_murica": (
        "AMAZON_TRIAL.EXE", "800x450", "#330000", "#ff6666",
        """
=========================================================
[БІО-НЕБЕЗПЕКА: ПРОТОКОЛ "АМАЗОНКА"]
=========================================================

СИСТЕМНЕ ПОВІДОМЛЕННЯ:
Код доступу до Південної Америки був розірваний на 
шматки і втрачений у болотах Амазонки (Коробка Трікстера).

ЗАВДАННЯ ДЛЯ ОПЕРАТИВНИКІВ:
1. Обрані оперативники по черзі занурюють руки в 
   ізольовану біо-камеру (без зорового контакту).
2. Серед місцевої флори та фауни (на дотик) необхідно 
   знайти фрагменти пароля (картонки).
3. Витягніть всі фрагменти назовні.

[УВАГА: ВМІСТ КОРОБКИ МОЖЕ ВИКЛИКАТИ СЕНСОРНИЙ ШОК]

Складіть знайдені фрагменти разом. 
Введіть отримане слово у головний термінал.
        """
    ),
    "australia": (
        "DREAMTIME_PROTOCOL.EXE", "800x450", "#331a00", "#FFaa00",
        """
=========================================================
[АВСТРАЛІЙСЬКИЙ ВУЗЕЛ: ІДЕНТИФІКАЦІЯ ТОТЕМІВ]
=========================================================

СИСТЕМНЕ ПОВІДОМЛЕННЯ:
У захисний бар'єр континенту проник "Чужий".

ЗАВДАННЯ:
1. У вас є 3-5 хвилин та набір для малювання.
2. Кожен оперативник малює ВЛАСНИЙ захисний оберіг.
3. Здайте їх Генералу. Він таємно додасть ФАЛЬШИВУ підробку.
4. Всі малюнки викладаються на стіл.

Ваша мета — колективним рішенням знайти підкидний 
артефакт та визначити, яка ТВАРИНА на ньому зображена.

У головному терміналі введіть НАЗВУ ТВАРИНИ як пароль.
        """
    ),
    "poles": (
        "ICE_TOURNAMENT_PROTOCOL.EXE", "850x500", "#001a33", "#b3d9ff",
        """
=========================================================
[ВЕЛИКИЙ ЛЬОДОВИЙ ТУРНІР: БИТВА ЗА ПОЛЮСИ]
=========================================================

СИСТЕМНЕ ПОВІДОМЛЕННЯ:
Код доступу до обох полюсів заблоковано. Для розблокування 
оголошено турнір - хокей.

[РОЗПОДІЛ ОСОБОВОГО СКЛАДУ НА ФРАКЦІЇ:]
1. Команда "АРКТИКА" 
2. Команда "ЛЬОДОВИК" 
3. Команда "ОБМОРОЖЕНИЙ АНУС" 
4. Команда "АНТАРКТИКА" 

ПРАВИЛА БОЮ:
Ціль — імпровізованою шайбою збити якомога більше мішеней 
на базі супротивника. 

[ПЕРШИЙ ЕТАП]:
Раунд 1: Арктика б'ється з Льодовиком.
Раунд 2: Обморожений Анус б'ється з Антарктикою.
ФІНАЛ: Двобій переможців!

ПЕРЕМОЖЦІ ОТРИМУЮТЬ ДОСТУП ДО ПАРОЛЮ А ТАКОЖ МІНІ ПРИЗ.

Введіть фінальний ПАРОЛЬ у термінал після турніру.
        """
    ),
    "cp1": (
        "CHECKPOINT_01.EXE", "800x400", "#1a1a1a", "#ff4444",
        """
=========================================================
[КРИТИЧНА ЗУПИНКА: МІННЕ ПОЛЕ]
=========================================================

СИСТЕМНЕ ПОВІДОМЛЕННЯ:
Виявлено склад із продовольством.
Доступ заблоковано. Периметр заміновано.

ЗАВДАННЯ "САПЕР":
Перед вами поле із чарок. 
Частина заповнена безпечною рідиною.
Частина заповнена отрутою.

ПРАВИЛА:
По черзі вибрати знаряд і деактивувати 
одну одиницю. Склад зі снеками відкриється лише тоді, 
коли поле буде повністю розміновано.

[ОЧІКУВАННЯ ПОВНОЇ ДЕАКТИВАЦІЇ...]
Введіть команду 'гойда' у термінал після успіху.
        """
    ),
    "cp2": (
        "ADMIRAL_MUTINY.EXE", "850x500", "#4d0000", "#ffffff",
        """
=========================================================
[КРИТИЧНА ПОДІЯ: БУНТ НА КОРАБЛІ]
=========================================================

ХОДЯТЬ ЧУТКИ, ЩО АДМІРАЛ ПРИКАРМАНИВ СОБІ ЦІЛУ ПРОВІЗІЮ СНЕКІВ І НЕ БАЖАЮ ДІЛИТИСЬ.
ЕКІПАЖ ВИМАГАЄ ПРОВІЗІЮ.
АДМІРАЛ БЛОКУЄ ДОСТУП ДО СКЛАДІВ.

ОГОЛОШЕНО "ПРОТОКОЛ ДУЕЛІ".
Екіпаж має виставити своїх Чемпіонів проти Адмірала 
у 5 дисциплінах:

1. СИЛА
2. ВИТРИМКА
3. РОЗУМ
4. ДУХ
5. СТРАТЕГІЯ

НАСЛІДКИ:
При екіпажу, снеки розідляють демократично за рішенням екіпажу.
При перемозі Адмірала, він одноосібно 
вирішує долю кожного снека.

По завершенню поєдинку, введіть "дрочувхарчо".
        """
    ),
}


def _asset(filename):
    return os.path.join(os.path.dirname(os.path.abspath(__file__)), "assets", filename)


def _make_popup(app, key, store_as=None):
    title, geometry, bg, fg, content = _POPUP_CONFIG[key]
    win = tk.Toplevel(app)
    win.title(title)
    win.geometry(geometry)
    win.configure(bg=bg)
    win.attributes("-topmost", True)
    text = tk.Text(win, font=("Courier New", 12, "bold"), bg=bg, fg=fg, bd=0)
    text.pack(padx=20, pady=20, fill=tk.BOTH, expand=True)
    text.insert(tk.END, content)
    text.config(state=tk.DISABLED)
    if store_as:
        setattr(app, store_as, win)
    return win


def _play_sound(args):
    try:
        subprocess.Popen(args, stderr=subprocess.PIPE, stdout=subprocess.PIPE)
    except Exception as e:
        print(f"ПОМИЛКА ЗВУКУ: {e}")


_RAINBOW_COLORS = [
    "#FF0000", "#FF4500", "#FF8C00", "#FFD700",
    "#ADFF2F", "#00FF7F", "#00FFFF", "#00BFFF",
    "#8A2BE2", "#FF00FF", "#FF69B4",
]


def _make_rainbow_popup(app, title, content, image_path=None):
    """
    Спливаюче вікно з переливною рамкою.
    Якщо image_path існує і PIL встановлено — показує картинку, інакше текст.
    """
    win = tk.Toplevel(app)
    win.title(title)
    win.geometry("700x500")
    win.configure(bg="#000000")
    win.attributes("-topmost", True)

    border = tk.Frame(win, bg="#FF0000", bd=6, relief=tk.SOLID)
    border.pack(fill=tk.BOTH, expand=True, padx=8, pady=8)

    inner = tk.Frame(border, bg="#0a0a0a")
    inner.pack(fill=tk.BOTH, expand=True, padx=4, pady=4)

    tk.Label(inner, text=title,
             font=("Courier New", 16, "bold"),
             bg="#0a0a0a", fg="#FFFFFF").pack(pady=(15, 5))

    shown_image = False
    if image_path and os.path.exists(image_path):
        try:
            from PIL import Image, ImageTk
            img = Image.open(image_path)
            img.thumbnail((560, 300))
            photo = ImageTk.PhotoImage(img)
            lbl = tk.Label(inner, image=photo, bg="#0a0a0a")
            lbl.image = photo 
            lbl.pack(pady=10)
            shown_image = True
        except Exception:
            pass  

    if not shown_image:
        t = tk.Text(inner, font=("Courier New", 14, "bold"),
                    bg="#0a0a0a", fg="#FFFFFF",
                    bd=0, relief=tk.FLAT, wrap=tk.WORD)
        t.pack(fill=tk.BOTH, expand=True, padx=20, pady=10)
        t.insert(tk.END, content)
        t.config(state=tk.DISABLED)

    tk.Button(inner, text="[ ЗАКРИТИ ]",
              font=("Courier New", 12, "bold"),
              bg="#222222", fg="#FFFFFF", bd=0,
              activebackground="#444444",
              command=win.destroy).pack(pady=(5, 15))

    _idx = [0]
    def _cycle():
        if not win.winfo_exists():
            return
        border.config(bg=_RAINBOW_COLORS[_idx[0] % len(_RAINBOW_COLORS)])
        _idx[0] += 1
        win.after(80, _cycle)
    _cycle()

    return win

def launch_quiz(app):         _make_popup(app, "quiz")
def launch_africa(app):       _make_popup(app, "africa")
def launch_murica(app):       _make_popup(app, "murica")
def launch_south_murica(app): _make_popup(app, "south_murica")
def launch_australia(app):    _make_popup(app, "australia")
def launch_poles(app):        _make_popup(app, "poles")
def launch_cp1(app):          _make_popup(app, "cp1",  store_as="cp1_win")
def launch_cp2(app):          _make_popup(app, "cp2",  store_as="cp2_win")
def launch_sumo(app):         _make_popup(app, "sumo", store_as="sumo_win")

_SIMON_COLORS        = ["#FF0000", "#00FF00", "#0088FF", "#FFFF00", "#FF00FF"]
_SIMON_ACTIVE_COLORS = ["#FFAAAA", "#AAFFAA", "#AAAAFF", "#FFFFAA", "#FFAAFF"]
_SIMON_FREQS         = [261, 293, 329, 392, 440]
_SIMON_ROUND_LENGTHS = [3, 4, 5, 6, 7]


def launch_simon(app):
    win = tk.Toplevel(app)
    win.title("ASIAN_SYNTH.EXE")
    win.geometry("800x400")
    win.configure(bg="#001100")
    win.attributes("-topmost", True)

    tk.Label(win, text="[СИСТЕМА БЕЗПЕКИ: АУДІО-ПАТЕРН]",
             font=("Courier New", 18, "bold"), bg="#001100", fg="#00FF00").pack(pady=20)

    app.simon_status = tk.Label(win, text="УВАГА: ЗАПАМ'ЯТАЙТЕ ПОСЛІДОВНІСТЬ",
                                font=("Courier New", 14), bg="#001100", fg="#FFFF00")
    app.simon_status.pack(pady=10)

    btn_frame = tk.Frame(win, bg="#001100")
    btn_frame.pack(pady=30)

    app.simon_btns = [
        tk.Button(btn_frame, bg=_SIMON_COLORS[i], activebackground=_SIMON_ACTIVE_COLORS[i],
                  width=10, height=5, relief=tk.RAISED, bd=5, state=tk.DISABLED,
                  command=lambda idx=i: _simon_click(app, idx))
        for i in range(5)
    ]
    for btn in app.simon_btns:
        btn.pack(side=tk.LEFT, padx=15)

    app.simon_win           = win
    app.simon_sequence      = []
    app.simon_player_step   = 0
    app.simon_current_round = 0

    app.after(2000, lambda: _simon_start_round(app))


def _simon_start_round(app):
    target_len = _SIMON_ROUND_LENGTHS[app.simon_current_round]
    app.simon_status.config(
        text=f"РАУНД {app.simon_current_round + 1}/{len(_SIMON_ROUND_LENGTHS)}. ГЕНЕРАЦІЯ СИГНАЛУ...",
        fg="#00FF00"
    )
    if len(app.simon_sequence) < target_len:
        app.simon_sequence = [random.randint(0, 4) for _ in range(target_len)]
    app.simon_player_step = 0
    for btn in app.simon_btns:
        btn.config(state=tk.DISABLED)
    app.after(1000, lambda: _simon_play_sequence(app, 0))


def _simon_play_sequence(app, index):
    if index < len(app.simon_sequence):
        _simon_flash_btn(app, app.simon_sequence[index])
        app.after(700, lambda: _simon_play_sequence(app, index + 1))
    else:
        app.simon_status.config(text="ВАША ЧЕРГА. ПОВТОРІТЬ СИГНАЛ.", fg="#FFFF00")
        for btn in app.simon_btns:
            btn.config(state=tk.NORMAL)


def _simon_flash_btn(app, idx):
    btn = app.simon_btns[idx]
    btn.config(bg=_SIMON_ACTIVE_COLORS[idx])
    _play_sound(["play", "-q", "-n", "synth", "0.3", "square", str(_SIMON_FREQS[idx]),
                 "fade", "0.05", "0.3", "0.1", "vol", "0.5"])
    app.after(300, lambda: btn.config(bg=_SIMON_COLORS[idx]))


def _simon_click(app, idx):
    _simon_flash_btn(app, idx)
    if idx != app.simon_sequence[app.simon_player_step]:
        app.simon_status.config(text="ПОМИЛКА! ПОРУШЕННЯ СИГНАЛУ. ПОВТОР...", fg="#FF0000")
        for btn in app.simon_btns:
            btn.config(state=tk.DISABLED)
        _play_sound(["play", "-q", "-n", "synth", "0.6", "sawtooth", "300:100",
                     "fade", "0", "0.6", "0.1", "vol", "0.5"])
        app.after(1500, lambda: _simon_start_round(app))
        return

    app.simon_player_step += 1
    if app.simon_player_step < len(app.simon_sequence):
        return

    for btn in app.simon_btns:
        btn.config(state=tk.DISABLED)
    app.simon_current_round += 1

    if app.simon_current_round >= len(_SIMON_ROUND_LENGTHS):
        _simon_finish(app)
    else:
        app.simon_status.config(text="ПАТЕРН ПРИЙНЯТО. ПІДГОТОВКА ДО НАСТУПНОГО...", fg="#00FF00")
        app.after(1500, lambda: _simon_start_round(app))


def _simon_finish(app):
    app.simon_status.config(
        text="ПІН-КОД РОЗБЛОКОВАВ АУДІОЩОДЕННИК! ТАМ ЗВУЧИТЬ СЛОВО йорфонлінлінг!",
        fg="#00FF00"
    )
    try:
        subprocess.Popen(["play", "-q", _asset("asian-gong-music.mp3")])
    except Exception as e:
        print(f"Помилка відтворення mp3: {e}")
    app.after(5000, app.simon_win.destroy)



_CASINO_SYMBOLS = ["💰", "🍻", "🖼️", "👍", "🦭", "🚽", "🫡", "☠️"]

_CASINO_REWARDS = {
    "💰": ("ДЖЕКПОТ",   "3 ШТРАФНІ НА ВИБІР БУДЬ-КОМУ!",         "#FFD700"),
    "🍻": ("ГОЙДА",     "ТОКЕН: ВИПИЙ З ІНШОЮ ЛЮДИНОЮ",          "#FF8C00"),
    "🖼️": ("НЕЙТРАЛ",   "ЛОВИ СЮРПРИЗ ІЗ СЕКРЕТНОЇ ПАПКИ...",    "#00FFFF"),
    "👍": ("ТАКЕ СОБІ", "ТИ ВЕЛИКИЙ МОЛОДЕЦЬ! УРА ТАК ТРИМАТИ!", "#AAAAAA"),
    "🦭": ("ПРОВАЛ",    "ВІДКРИВАЮ ВІДЕО МОРСЬКОГО ЛЕВА...",      "#FF00FF"),
    "🚽": ("СУПЕР",     "VIP-ПЕРЕПУСТКА: 10 ХВИЛИН НА ПОПІСЯТИ", "#00FF00"),
    "🫡": ("ХІХІ",     "ПІДНІМІТЬ КЕЛИХ ІЗ ГЕНЕРАЛОМ!",          "#FFFF00"),
    "☠️": ("СМЕРТЬ",    "ФАТАЛІТІ: РЕВО З ГОРІЛКОЮ!",             "#FF0000"),
}


_CASINO_ODDS = [
    (0.08, "💰"), # 8% ДЖЕКПОТ (3 штрафні іншим)
    (0.20, "☠️"), # 12% СМЕРТЬ (Рево + Горілка)
    (0.30, "🚽"), # 10% VIP Туалет
    (0.45, "🍻"), # 15% Пити з іншим
    (0.55, "🫡"), # 10% Пити з Генералом
    (0.65, "🦭"), # 20% Морський Лев (було 15%)
    (0.95, "🖼️"), # 20% Секретна Фотка (було 15%)
    (1.00, "👍"), # 5% Пустушка (було 15% - тепер майже не випадає)
]

def _pick_symbol():
    r = random.random()
    for threshold, sym in _CASINO_ODDS:
        if r < threshold:
            return sym
    return "👍"

def _show_crazy_popup(app, filepath):
    """Створює дике спливаюче вікно з рамкою, що блимає, та ПІДТРИМКОЮ АНІМОВАНИХ GIF."""
    win = tk.Toplevel(app)
    win.title("!!! JACKPOT SURPRISE !!!")
    win.attributes("-topmost", True)
    win.overrideredirect(True) # Прибирає віндові кнопки, робить як вірус
    
    # Центруємо вікно (600x600)
    sw = win.winfo_screenwidth()
    sh = win.winfo_screenheight()
    x = (sw - 600) // 2
    y = (sh - 600) // 2
    win.geometry(f"600x600+{x}+{y}")

    # Рамка, яка буде змінювати колір
    border_frame = tk.Frame(win, bd=25)
    border_frame.pack(fill=tk.BOTH, expand=True)

    lbl = tk.Label(border_frame, bg="black")
    lbl.pack(padx=10, pady=10, fill=tk.BOTH, expand=True)

    # МАГІЯ ДЛЯ АНІМАЦІЇ ГІФОК
    frames = []
    is_gif = filepath.lower().endswith(".gif")
    
    try:
        if is_gif:
            i = 0
            while True:
                frames.append(tk.PhotoImage(file=filepath, format=f"gif -index {i}"))
                i += 1
        else:
            frames.append(tk.PhotoImage(file=filepath))
    except Exception:
        pass # Кінець кадрів або помилка завантаження

    if frames:
        lbl.image_frames = frames 
        def update_frame(idx=0):
            if win.winfo_exists():
                lbl.config(image=frames[idx])
                if is_gif and len(frames) > 1:
                    win.after(50, update_frame, (idx + 1) % len(frames))
        update_frame(0)
    else:
        lbl.config(text="[ФОТО МАЄ БУТИ .PNG АБО .GIF]", 
                   font=("Courier New", 20, "bold"), fg="white", bg="black")

    # Райдужна епілепсія
    colors = ["#FF0000", "#00FF00", "#0000FF", "#FFFF00", "#FF00FF", "#00FFFF", "#FFFFFF"]
    def flash():
        if win.winfo_exists():
            c = random.choice(colors)
            win.configure(bg=c)
            border_frame.configure(bg=c)
            win.after(80, flash) 

    flash()
    
    # Закриваємо цей треш по кліку мишкою в будь-яке місце
    win.bind("<Button-1>", lambda e: win.destroy())
    lbl.bind("<Button-1>", lambda e: win.destroy())

def _setup_casino_spin(app, win, slots_label, info_label, on_spin_done, cost_list=None, cost_label=None):
    def spin(spins_left=20):
        if spins_left > 0:
            s1, s2, s3 = (random.choice(_CASINO_SYMBOLS) for _ in range(3))
            slots_label.config(text=f"[ {s1} | {s2} | {s3} ]")
            # М'який "тік" крутіння барабана
            _play_sound(["play", "-q", "-n", "synth", "0.03", "triangle", "400", "fade", "0.01", "0.03", "0.01", "vol", "0.3"])
            win.after(100, lambda: spin(spins_left - 1))
        else:
            sym = _pick_symbol()
            slots_label.config(text=f"[ {sym} | {sym} | {sym} ]")
            on_spin_done(sym)
            if cost_list and cost_label:
                cost_label.config(text=f"ЦІНА НАСТУПНОГО СПІНУ:\n>>> {random.choice(cost_list)} <<<")
            spin_btn.config(state=tk.NORMAL)

    def on_click():
        spin_btn.config(state=tk.DISABLED)
        info_label.config(text="КРУТИМО БАРАБАНИ...", fg="#FFFF00")
        spin()

    spin_btn = tk.Button(win, text="КРУТИТИ РУЛЕТКУ",
                         font=("Courier New", 18, "bold"),
                         bg="#FFFFFF", fg="#000000", command=on_click)
    spin_btn.pack(pady=20)
    return spin_btn


# ---------------------------------------------------------------------------
# Казино 1: ТІНЬОВЕ (за фізичні завдання)
# ---------------------------------------------------------------------------

_CASINO1_COSTS = [
    "ПРИСІДАННЯ (15 РАЗІВ)",
    "ВІДЖИМАННЯ (10 РАЗІВ)",
    "РОЗПОВІСТИ АНЕКДОТ",
    "МОРСЬКЕ ТАТУ (МАЛЮЮТЬ НА ТІЛІ)",
    "СКЛЯНКА ВОДИ",
    "ПЛАНКА (1 ХВИЛИНА)",
]

def launch_casino_tasks(app):
    win = tk.Toplevel(app)
    win.title("BLACK_MARKET_TASKS.EXE")
    win.geometry("750x550")
    win.configure(bg="#110011")
    win.attributes("-topmost", True)

    tk.Label(win, text="[ ТІНЬОВЕ КАЗИНО (ОПЛАТА БОЛЕМ) ]",
             font=("Courier New", 22, "bold"), bg="#110011", fg="#FF00FF").pack(pady=10)

    cost_label = tk.Label(win,
                          text=f"ЦІНА СУТО ЦЬОГО СПІНУ:\n>>> {random.choice(_CASINO1_COSTS)} <<<",
                          font=("Courier New", 16, "bold"), bg="#110011", fg="#FF4444")
    cost_label.pack(pady=15)

    slots_label = tk.Label(win, text="[ ? | ? | ? ]",
                           font=("Courier New", 60, "bold"), bg="#110011", fg="#FFFFFF")
    slots_label.pack(pady=20)

    info_label = tk.Label(win, text="ВИКОНАЙ ЗАВДАННЯ ТА ОЧІКУЙ ПРОКРУТКИ",
                          font=("Courier New", 14), bg="#110011", fg="#AAAAAA")
    info_label.pack(pady=10)

    def on_result(sym):
        name, desc, color = _CASINO_REWARDS[sym]
        info_label.config(text=f"=== {name} ===\n{desc}", fg=color)
        
        # Радісний звук результату
        _play_sound(["play", "-q", "-n", "synth", "0.4", "triangle", "600:800", "fade", "0.05", "0.4", "0.1", "vol", "0.4"])

        if sym == "🖼️":
            chosen_pic = _asset("random_pic.jpg") 
            try:
                pics_dir = _asset("pics")
                if os.path.exists(pics_dir):
                    images = [f for f in os.listdir(pics_dir) if f.lower().endswith(('.png', '.gif'))]
                    if images:
                        chosen_pic = os.path.join(pics_dir, random.choice(images))
            except Exception:
                pass
            _show_crazy_popup(app, chosen_pic)

        if sym == "🦭":
            _show_crazy_popup(app, _asset("sealion.gif"))

    _setup_casino_spin(app, win, slots_label, info_label, on_result,
                       cost_list=_CASINO1_COSTS, cost_label=cost_label)
    app.casino_tasks_win = win

# ---------------------------------------------------------------------------
# Казино 2: VIP (мультиплікатор очок)
# ---------------------------------------------------------------------------

_VIP_SYMBOLS  = ["💎", "7️⃣", "🔔", "🍒", "💩"]
_VIP_OUTCOMES = [
    (0.05, "💎", 10, "#00FFFF"), 
    (0.12, "7️⃣",  3, "#00FF00"), 
    (0.25, "🍒",  2, "#FFFF00"), 
    (0.40, "🔔",  1, "#AAAAAA"), 
    (1.00, "💩",  0, "#FF0000"), 
]

def _pick_vip_outcome():
    r = random.random()
    for threshold, sym, mult, color in _VIP_OUTCOMES:
        if r < threshold:
            return sym, mult, color
    return "💩", 0, "#FF0000"

def launch_casino_points(app):
    win = tk.Toplevel(app)
    win.title("VIP_CRYPTO_SLOTS.EXE")
    win.geometry("750x600")
    win.configure(bg="#1a1100")
    win.attributes("-topmost", True)

    tk.Label(win, text="[ ФІНАНСОВА БІРЖА ГЕНЕРАЛА ]",
             font=("Courier New", 22, "bold"), bg="#1a1100", fg="#FFD700").pack(pady=10)

    slots_label = tk.Label(win, text="[ ? | ? | ? ]",
                           font=("Courier New", 60, "bold"), bg="#1a1100", fg="#FFFFFF")
    slots_label.pack(pady=30)

    info_label = tk.Label(win, text="ОБЕРІТЬ РОЗМІР СТАВКИ ДЛЯ ПРОКРУТКИ",
                          font=("Courier New", 14), bg="#1a1100", fg="#AAAAAA")
    info_label.pack(pady=10)

    bet_btns = []

    def spin_vip(bet_amount, spins_left=20):
        if spins_left > 0:
            s1, s2, s3 = (random.choice(_VIP_SYMBOLS) for _ in range(3))
            slots_label.config(text=f"[ {s1} | {s2} | {s3} ]")
            # М'який "тік" крутіння барабана
            _play_sound(["play", "-q", "-n", "synth", "0.03", "triangle", "450", "fade", "0.01", "0.03", "0.01", "vol", "0.3"])
            win.after(80, lambda: spin_vip(bet_amount, spins_left - 1))
        else:
            sym, mult, color = _pick_vip_outcome()
            if mult == 0:
                bad = [s for s in _VIP_SYMBOLS if s != "💩"]
                slots_label.config(text=f"[ 💩 | {random.choice(bad)} | {random.choice(bad)} ]")
                info_label.config(
                    text=f"ПРОВАЛ! В Гугл Таблиці:\n>>> ВІДНІМІТЬ {bet_amount} ОЧОК <<<",
                    fg=color)
                # Сумний звук програшу (спадає вниз)
                _play_sound(["play", "-q", "-n", "synth", "0.6", "triangle", "250:100", "fade", "0.1", "0.6", "0.2", "vol", "0.4"])
            else:
                slots_label.config(text=f"[ {sym} | {sym} | {sym} ]")
                net = (bet_amount * mult) - bet_amount
                if mult == 1:
                    info_label.config(
                        text="ПОВЕРНЕННЯ СТАВКИ! В Гугл Таблиці:\n>>> НІЧОГО НЕ ЗМІНЮЙТЕ (0) <<<",
                        fg=color)
                    # Нейтральний звук
                    _play_sound(["play", "-q", "-n", "synth", "0.3", "triangle", "500", "fade", "0.05", "0.3", "0.1", "vol", "0.3"])
                else:
                    info_label.config(
                        text=f"ВИГРАШ x{mult}! В Гугл Таблиці:\n>>> ДОДАЙТЕ {net} ОЧОК <<<",
                        fg=color)
                    # Радісний звук виграшу (підіймається вгору)
                    _play_sound(["play", "-q", "-n", "synth", "0.5", "triangle", "800:1200", "fade", "0.05", "0.5", "0.1", "vol", "0.4"])

            for btn in bet_btns:
                btn.config(state=tk.NORMAL)

    def on_bet(amount):
        for btn in bet_btns:
            btn.config(state=tk.DISABLED)
        info_label.config(text=f"СТАВКА {amount} ПРИЙНЯТА. КРУТИМО...", fg="#FFFF00")
        spin_vip(amount)

    btn_frame = tk.Frame(win, bg="#1a1100")
    btn_frame.pack(pady=20)
    for b in [10, 50, 100, 1000]:
        btn = tk.Button(btn_frame, text=f"СТАВКА {b}",
                        font=("Courier New", 14, "bold"),
                        bg="#FFD700", fg="#000000", width=10,
                        command=lambda amt=b: on_bet(amt))
        btn.pack(side=tk.LEFT, padx=10)
        bet_btns.append(btn)

    app.casino_points_win = win