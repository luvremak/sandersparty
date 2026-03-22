# command_parser.py
import tkinter as tk
import minigames

MINIGAME_CONFIG = {
    "1": (minigames.launch_quiz,         "ВІКТОРИНУ ЗАПУЩЕНО. ВВЕДІТЬ ЗГЕНЕРОВАНИЙ PIN-КОД:"),
    "2": (minigames.launch_africa,       "АНАЛІЗ РІДИНИ АКТИВНО. ВВЕДІТЬ ПАРОЛЬ:"),
    "3": (minigames.launch_murica,       "МАЛЮВАННЯ АКТИВНО. ВВЕДІТЬ ПАРОЛЬ:"),
    "4": (minigames.launch_south_murica, "БІО-КАМЕРА ВІДКРИТА. ВВЕДІТЬ ЗІБРАНИЙ ПАРОЛЬ:"),
    "5": (minigames.launch_australia,    "ДРОП ТОТЕМІВ. ВВЕДІТЬ ПАРОЛЬ:"),
    "6": (minigames.launch_simon,        "СИНТЕЗАТОР ЗАПУЩЕНО. ВВЕДІТЬ ЗГЕНЕРОВАНИЙ PIN-КОД:"),
    "7": (minigames.launch_poles,        "ЛЬОДОВИЙ ТУРНІР АКТИВНО. ВВЕДІТЬ ПАРОЛЬ:"),
    "8": (minigames.launch_poles,        "ЛЬОДОВИЙ ТУРНІР АКТИВНО. ВВЕДІТЬ ПАРОЛЬ:"),
}

CONTINENT_HINTS = {
    "1": "ВВЕДІТЬ 'старт' ДЛЯ ЗАПУСКУ ВІКТОРИНИ АБО ВВЕДІТЬ PIN-КОД:",
    "2": "ВВЕДІТЬ 'старт' ДЛЯ АНАЛІЗУ АБО ВВЕДІТЬ ПАРОЛЬ:",
    "3": "ВВЕДІТЬ 'старт' ДЛЯ ПЕРЕГЛЯДУ ЗАВДАННЯ АБО ВВЕДІТЬ ПАРОЛЬ-ЛОКАЦІЮ:",
    "4": "ВВЕДІТЬ 'старт' ДЛЯ ПОШУКУ ФРАГМЕНТІВ АБО ВВЕДІТЬ ПАРОЛЬ:",
    "5": "ВВЕДІТЬ 'старт' ДЛЯ ПЕРЕГЛЯДУ ЗАВДАННЯ АБО ВВЕДІТЬ ПАРОЛЬ-ТВАРИНУ:",
    "6": "ВВЕДІТЬ 'старт' ДЛЯ АКТИВАЦІЇ АУДІО-СИНТЕЗАТОРА АБО ВВЕДІТЬ PIN-КОД:",
    "7": "ВВЕДІТЬ 'старт' ДЛЯ АКТИВАЦІЇ ТУРНІРУ АБО ВВЕДІТЬ ПАРОЛЬ:",
    "8": "ВВЕДІТЬ 'старт' ДЛЯ АКТИВАЦІЇ ТУРНІРУ АБО ВВЕДІТЬ ПАРОЛЬ:",
    "9": "ВВЕДІТЬ 'старт' ДЛЯ ЗАПУСКУ ТОТАЛІЗАТОРА АБО КІЛЬКІСТЬ ВГАДАНИХ БОЇВ (1-19):",
}
_DEFAULT_HINT = "ВВЕДІТЬ КЛЮЧ-ДЕШИФРАТОР:"

LINKED_CONTINENTS = [
    {"7", "8"},
]

SUMO_RESULTS = [
    (range(15, 20), None,    "ПІДЬОТ! ПРОХІДНИЙ БАЛ."),
    (range(11, 15), "error", "ШТРАФ: ЗАСПІВАТИ АНІМЕ ОПЕНІНГ!"),
    (range(6,  11), "error", "ШТРАФ: ВЕЛИКИЙ КАМПАЙ (ВСІ П'ЮТЬ!)"),
    (range(1,   6), "error", "ШТРАФ: СИМУЛЯЦІЯ СУМО (2 БОРЦІ + 1 СУДДЯ)!"),
    (range(0,   1), "error", "АБСОЛЮТНИЙ ПРОВАЛ. ХАРАКІРІ!"),
]

SERVICE_COMMANDS = {
    "clear":       ("cp1_win",  "ПОЛЕ РОЗМІНОВАНО. ПРОВІЗІЮ РОЗБЛОКОВАНО."),
    "mutiny_done": ("cp2_win",  "БУНТ ЗАВЕРШЕНО."),
    "гойда":       ("cp1_win",  "ПОЛЕ РОЗМІНОВАНО. ПРОВІЗІЮ РОЗБЛОКОВАНО."),
    "дрочувхарчо": ("cp2_win",  "БУНТ ЗАВЕРШЕНО."),
}

CHECKPOINTS = [
    (2, "cp1_triggered", minigames.launch_cp1, "[СИСТЕМНЕ ПЕРЕХОПЛЕННЯ] ВИЯВЛЕНО КРИТИЧНУ ПОДІЮ!"),
    (5, "cp2_triggered", minigames.launch_cp2, "[СИСТЕМНЕ ПЕРЕХОПЛЕННЯ] ВИЯВЛЕНО КРИТИЧНУ ПОДІЮ!"),
]

FINAL_PASSWORD = "кайфохата"


def _close_popup(app, attr):
    win = getattr(app, attr, None)
    if win:
        try:
            win.destroy()
        except Exception:
            pass
    setattr(app, attr, None)


def _solve_continent(app, cid):
    """Позначає континент(и) як solved, враховуючи зв'язані пари."""
    ids_to_solve = {cid}
    for group in LINKED_CONTINENTS:
        if cid in group:
            ids_to_solve |= group
            break

    letters = []
    for i in ids_to_solve:
        if i in app.continents:
            app.continents[i]["solved"] = True
            letters.append(app.continents[i]["letter"])

    return ids_to_solve, letters


def _trigger_checkpoints(app):
    solved_count = sum(1 for c in app.continents.values() if c["solved"])
    for min_solved, attr, launch_fn, message in CHECKPOINTS:
        if solved_count >= min_solved and not getattr(app, attr, False):
            setattr(app, attr, True)
            app.print_line(f"\n{message}", tag="error", delay=30)
            launch_fn(app)

def _handle_auth(app, cmd):
    if cmd == "алкоголь":
        app.print_line("ДОСТУП ДОЗВОЛЕНО.", delay=30)
        app.state = "MENU"
        app.show_menu()
    else:
        app.print_line("ПОМИЛКА ДОСТУПУ.", tag="error", delay=30)


def _handle_menu(app, cmd):
    if cmd == "close":
        for attr in ("sumo_win", "cp1_win", "cp2_win", "casino_tasks_win", "casino_points_win"):
            _close_popup(app, attr)
        return

    if cmd in SERVICE_COMMANDS:
        win_attr, message = SERVICE_COMMANDS[cmd]
        _close_popup(app, win_attr)
        app.print_line(message, delay=0)
        return

    if cmd == "casino1":
        minigames.launch_casino_tasks(app)
        app.print_line("УВАГА! ВІДКРИТО ТІНЬОВЕ КАЗИНО (ОПЛАТА ЗАВДАННЯМИ).", delay=0)
        return

    if cmd == "casino2":
        minigames.launch_casino_points(app)
        app.print_line("УВАГА! ВІДКРИТО VIP-КАЗИНО (ОПЛАТА ОЧКАМИ).", delay=0)
        return

    if cmd in app.continents:
        cont = app.continents[cmd]
        if cont["solved"]:
            app.print_line("ЦЯ ЛОКАЦІЯ ВЖЕ ЗЛАМАНА.", tag="error", delay=10)
            return
        app.active_continent = cmd
        app.state = "CONTINENT"
        app.print_line(f"ПІДКЛЮЧЕННЯ ДО СЕРВЕРІВ: {cont['name']}...", delay=30)
        app.print_line(CONTINENT_HINTS.get(cmd, _DEFAULT_HINT), delay=0)
        return

    if cmd == "unlock":
        if not all(c["solved"] for c in app.continents.values()):
            app.print_line("ДОСТУП ЗАБОРОНЕНО. ЗБЕРІТЬ УСІ ЛІТЕРИ.", tag="error", delay=20)
        else:
            app.state = "FINAL"
            app.print_line("БАЗА ДАНИХ: ФІНАЛЬНИЙ РУБІЖ.", delay=30)
            app.print_line("ВВЕДІТЬ ФІНАЛЬНИЙ ПАРОЛЬ ЗІБРАНИЙ З ЛІТЕР:", delay=0)
        return

    app.print_line("НЕВІДОМА КОМАНДА.", tag="error", delay=10)


def _handle_sumo(app, cmd):
    """Повертає True, якщо команду оброблено (і не треба іти до перевірки пароля)."""
    cont = app.continents["9"]

    if cmd == "старт":
        minigames.launch_sumo(app)
        app.print_line("ВВЕДІТЬ КІЛЬКІСТЬ ВГАДАНИХ МАТЧІВ (1-19) АБО ПАРОЛЬ-МІСТО:", delay=0)
        return True

    if cmd.isdigit():
        score = int(cmd)
        for score_range, tag, message in SUMO_RESULTS:
            if score in score_range:
                pwd = cont["pwd"].upper()
                label = f"[{score_range.start}-{score_range.stop - 1}]" if score_range.start != 0 else "[0]"
                app.print_line(f"{label} {message}\nПАРОЛЬ: {pwd}. ВВЕДІТЬ ЙОГО:", tag=tag or "default", delay=10)
                return True
        app.print_line("НЕКОРЕКТНА КІЛЬКІСТЬ. ВВЕДІТЬ ВІД 0 ДО 19.", tag="error")
        return True

    return False


def _handle_continent(app, cmd):
    cid  = app.active_continent
    cont = app.continents[cid]

    if cmd == "старт" and cid in MINIGAME_CONFIG:
        launch_fn, message = MINIGAME_CONFIG[cid]
        launch_fn(app)
        app.print_line(message, delay=0)
        return

    if cid == "9" and _handle_sumo(app, cmd):
        return

    if cmd == cont["pwd"]:
        solved_ids, letters = _solve_continent(app, cid)
        letter_str = ", ".join(letters)

        if len(solved_ids) > 1:
            app.print_line(f"БІНОКУЛЯРНИЙ ЗЛОМ УСПІШНИЙ. ОТРИМАНО ЛІТЕРУ: {letter_str}", delay=30)
        else:
            app.print_line(f"ЗЛОМ УСПІШНИЙ. ОТРИМАНО ЛІТЕРУ: {letter_str}", delay=30)

        _trigger_checkpoints(app)
    else:
        app.print_line("НЕВІРНИЙ КЛЮЧ. ЗАХИСТ АКТИВОВАНО.", tag="error", delay=20)

    app.state = "MENU"
    app.show_menu()


def _handle_final(app, cmd):
    if cmd == FINAL_PASSWORD:
        app.print_line("ПАРОЛЬ ПРИЙНЯТО. ДЕШИФРАЦІЯ УСПІШНА...", delay=50)
        app.print_line("\n[СИСТЕМА] РЯДОВОГО ЄГЕРЯ ВРЯТОВАНО. СЛАВА УКРАЇНІ!", delay=50)
        app.state = "DONE"
    else:
        app.print_line("СИСТЕМА НЕ ПРИЙМАЄ ПАРОЛЬ.", tag="error", delay=20)
        app.state = "MENU"
        app.show_menu()

_STATE_HANDLERS = {
    "AUTH":      _handle_auth,
    "MENU":      _handle_menu,
    "CONTINENT": _handle_continent,
    "FINAL":     _handle_final,
}


def handle_input(app, cmd):
    if not cmd:
        return
    handler = _STATE_HANDLERS.get(app.state)
    if handler:
        handler(app, cmd)
