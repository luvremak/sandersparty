# terminal_ui.py
import tkinter as tk
import webbrowser
import os
from map import RAW_MAP, get_continent_id_by_coords

_FONT_MAIN  = ("Courier New", 10, "bold")
_FONT_INPUT = ("Courier New", 14, "bold")
_FONT_LABEL = ("Courier New", 14, "bold")

_COLOR_FG      = "#00FF00"
_COLOR_BG      = "black"
_COLOR_ERR     = "#FF0000"
_COLOR_LOCKED  = "#333333"
_COLOR_WATER   = "#001a00"


class BaseTerminal(tk.Tk):
    def __init__(self):
        super().__init__()

        self.attributes("-fullscreen", True)
        self.configure(bg=_COLOR_BG)

        self._build_console()
        self._build_input()
        self.bind("<Escape>", lambda e: self.destroy())

        self.is_typing   = False
        self.print_queue = []
        self.continents  = {}  # заповнюється в дочірньому класі

    # ------------------------------------------------------------------
    # UI-будівники
    # ------------------------------------------------------------------

    def _build_console(self):
        self.console = tk.Text(
            self, font=_FONT_MAIN, bg=_COLOR_BG, fg=_COLOR_FG,
            insertbackground=_COLOR_FG, bd=0, highlightthickness=0,
            state=tk.DISABLED,
        )
        self.console.pack(padx=20, pady=20, fill=tk.BOTH, expand=True)

        tag_styles = {
            "locked":    {"foreground": _COLOR_LOCKED},
            "unlocked":  {"foreground": _COLOR_FG},
            "default":   {"foreground": _COLOR_FG},
            "error":     {"foreground": _COLOR_ERR},
            "water":     {"foreground": _COLOR_WATER},
            "highlight": {"foreground": "#FFFFFF", "background": "#006600"},
        }
        for tag, kwargs in tag_styles.items():
            self.console.tag_config(tag, **kwargs)

    def _build_input(self):
        frame = tk.Frame(self, bg=_COLOR_BG)
        frame.pack(fill=tk.X, padx=20, pady=10)

        tk.Label(frame, text="> ", font=_FONT_LABEL,
                 bg=_COLOR_BG, fg=_COLOR_FG).pack(side=tk.LEFT)

        self.entry = tk.Entry(frame, font=_FONT_INPUT,
                              bg=_COLOR_BG, fg=_COLOR_FG,
                              bd=0, highlightthickness=0)
        self.entry.pack(side=tk.LEFT, fill=tk.X, expand=True)
        self.entry.focus()

    # ------------------------------------------------------------------
    # Черга виводу
    # ------------------------------------------------------------------

    def print_line(self, text, tag="default", delay=0):
        self.print_queue.append((text, tag, delay))
        if not self.is_typing:
            self._process_queue()

    def _process_queue(self):
        if not self.print_queue:
            self.is_typing = False
            return

        self.is_typing = True
        text, tag, delay = self.print_queue.pop(0)

        self.console.config(state=tk.NORMAL)
        if delay == 0:
            self.console.insert(tk.END, text + "\n", tag)
            self.console.see(tk.END)
            self.console.config(state=tk.DISABLED)
            self._process_queue()
        else:
            self._type_char(text, tag, delay, 0)

    def _type_char(self, text, tag, delay, index):
        if index < len(text):
            self.console.config(state=tk.NORMAL)
            self.console.insert(tk.END, text[index], tag)
            self.console.see(tk.END)
            self.console.config(state=tk.DISABLED)
            self.after(delay, self._type_char, text, tag, delay, index + 1)
        else:
            self.console.config(state=tk.NORMAL)
            self.console.insert(tk.END, "\n", tag)
            self.console.config(state=tk.DISABLED)
            self._process_queue()

    # ------------------------------------------------------------------
    # Карта
    # ------------------------------------------------------------------

    def draw_map(self):
        self.console.config(state=tk.NORMAL)
        self.console.insert(tk.END,
            "\n============= ГЛОБАЛЬНИЙ РАДАР: ПОШУК РЯДОВОГО ЄГЕРЯ =============\n\n",
            "default")

        for y, line in enumerate(RAW_MAP.strip("\n").split("\n")):
            for x, char in enumerate(line):
                if char == "@":
                    cid = get_continent_id_by_coords(x, y)
                    tag = "unlocked" if (cid and self.continents[cid]["solved"]) else "locked"
                else:
                    tag = "water"
                self.console.insert(tk.END, char, tag)
            self.console.insert(tk.END, "\n")

        self.console.insert(tk.END, "\nЛОКАЦІЇ:\n", "default")
        for i, (key, data) in enumerate(self.continents.items(), 1):
            status = "[ONLINE]" if data["solved"] else "[OFFLINE]"
            tag    = "unlocked" if data["solved"] else "locked"
            self.console.insert(tk.END, f" {key}. {data['name'][:12].ljust(12)} {status}   ", tag)
            if i % 3 == 0:
                self.console.insert(tk.END, "\n")

        self.console.insert(tk.END,
            "\n==================================================================\n",
            "default")
        self.console.see(tk.END)
        self.console.config(state=tk.DISABLED)

    # ------------------------------------------------------------------
    # Меню
    # ------------------------------------------------------------------

    def show_menu(self):
        self.draw_map()
        collected = [
            data["letter"] if data["solved"] else "_"
            for data in self.continents.values()
        ]
        self.print_line(f"\n ЗІБРАНИЙ КОД ДЕШИФРАТОРА: {' '.join(collected)}", delay=0)
        self.print_line(" ОБЕРІТЬ ЛОКАЦІЮ ДЛЯ ЗЛОМУ (1-9) АБО ВВЕДІТЬ СЕКРЕТНУ КОМАНДУ:", delay=0)

    # ------------------------------------------------------------------
    # Утиліти
    # ------------------------------------------------------------------

    def play_video(self, filename):
        self.print_line(f"[{filename}] ЗАВАНТАЖЕННЯ МЕДІА...", tag="default", delay=30)
        webbrowser.open(f"file://{os.path.abspath(filename)}")