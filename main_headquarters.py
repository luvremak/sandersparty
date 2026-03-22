# main_headquarters.py
import tkinter as tk
from terminal_ui import BaseTerminal
from command_parser import handle_input
from continents import europa, africa, murica, south_murica, australia, asia, north_pole, south_pole, japan

class MainHeadquarters(BaseTerminal):
    def __init__(self):
        super().__init__()
        self.title("LOST.PY - MAIN HEADQUARTERS")
        
        self.continents = {
            "1": europa.DATA,
            "2": africa.DATA,
            "3": murica.DATA,
            "4": south_murica.DATA,
            "5": australia.DATA,
            "6": asia.DATA,
            "7": north_pole.DATA,  
            "8": south_pole.DATA,
            "9": japan.DATA        
        }
        
        self.state = "AUTH"
        self.active_continent = None
        
        self.entry.bind("<Return>", self.on_enter)
        
        self.print_line("ІНІЦІАЛІЗАЦІЯ ГОЛОВНОГО ШТАБУ...", delay=50)
        self.print_line("ВВЕДІТЬ ПАРОЛЬ ДОСТУПУ:", delay=50)

    def on_enter(self, event):
        if self.is_typing: return
        cmd = self.entry.get().strip().lower()
        self.entry.delete(0, tk.END)
        
        self.console.config(state=tk.NORMAL)
        self.console.insert(tk.END, f"> {cmd}\n", "default")
        self.console.config(state=tk.DISABLED)
        
        handle_input(self, cmd)

if __name__ == "__main__":
    app = MainHeadquarters()
    app.mainloop()