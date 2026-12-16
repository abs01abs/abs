import random
import tkinter as tk
 
FON = "#1e1e2e"
KARTA = "#313244"
HOVER = "#45475a"
MATN = "#cdd6f4"
ASOSIY = "#89b4fa"
YASHIL = "#a6e3a1"
QIZIL = "#f38ba8"
 
# (savol, to'g'ri javob, qolgan 3 ta variant)
SAVOLLAR = [
    ("2 + 2 * 2 nechaga teng?", "6", "8", "4", "10"),
    ("Tkinter qaysi tilda ishlatiladi?", "Python", "Java", "C++", "PHP"),
    ("Class'dan yaratilgan narsa nima?", "Obyekt", "Modul", "Sikl", "Fayl"),
    ("Konstruktor metodi qaysi?", "__init__", "__str__", "__main__", "start"),
    ("Obyektning o'ziga qaysi so'z ishora qiladi?", "self", "this", "me", "obj"),
    ("Bir class boshqasidan xususiyat olishi nima?", "Meros", "Sikl", "Import", "Rekursiya"),
    ("Funksiya qaysi so'z bilan yaratiladi?", "def", "func", "function", "fn"),
    ("Ro'yxatga element qo'shish metodi?", "append()", "add()", "push()", "plus()"),
    ("Qaysi tur o'zgarmas?", "tuple", "list", "dict", "set"),
    ("Oynani ochiq ushlab turadigan metod?", "mainloop()", "run()", "show()", "open()"),
    ("Matn kiritish widgeti qaysi?", "Entry", "Label", "Button", "Frame"),
    ("len('Salom') natijasi?", "5", "4", "6", "Xato"),
    ("10 // 3 nechaga teng?", "3", "3.33", "1", "4"),
    ("Xatoni ushlash uchun nima ishlatiladi?", "try / except", "if / else", "for / in", "with / as"),
    ("Widgetni joylashtirish usuli qaysi?", "grid()", "place_in()", "set()", "draw()"),
]
 
 
class TestApp(tk.Tk):
    def __init__(self):
        super().__init__()
        self.title("Test dasturi")
        self.geometry("560x520")
        self.resizable(False, False)
        self.configure(bg=FON)
        self.boshlash()
 
    def yozuv(self, matn, olcham=13, rang=MATN, pady=8):
        label = tk.Label(self, text=matn, bg=FON, fg=rang,
                         font=("Segoe UI", olcham, "bold"), wraplength=500)
        label.pack(pady=pady)
        return label
 
    def tugma(self, matn, buyruq):
        # Label'dan tugma: rang barcha tizimlarda bir xil ko'rinadi
        t = tk.Label(self, text=matn, bg=KARTA, fg=MATN, cursor="hand2",
                     font=("Segoe UI", 12), pady=10)
        t.pack(fill="x", padx=50, pady=5)
        t.bind("<Button-1>", lambda e: buyruq())
        t.bind("<Enter>", lambda e: self.hover(t, KARTA, HOVER))
        t.bind("<Leave>", lambda e: self.hover(t, HOVER, KARTA))
        return t
 
    def hover(self, widget, eski, yangi):
        if widget.cget("bg") == eski:
            widget.config(bg=yangi)
 
    def tozalash(self):
        for widget in self.winfo_children():
            widget.destroy()
 
    def boshlash(self):
        self.savollar = random.sample(SAVOLLAR, 10)
        self.indeks = 0
        self.ball = 0
        self.korsatish()
 
    def korsatish(self):
        self.tozalash()
        self.javob_berildi = False
        matn, self.togri, *boshqa = self.savollar[self.indeks]
 
        self.yozuv(f"Savol {self.indeks + 1}/10   |   Ball: {self.ball}", 11, ASOSIY, 15)
 
        chiziq = tk.Canvas(self, width=460, height=8, bg=KARTA, highlightthickness=0)
        chiziq.pack()
        chiziq.create_rectangle(0, 0, 46 * (self.indeks + 1), 8, fill=ASOSIY, width=0)
 
        self.yozuv(matn, 16, MATN, 30)
 
        variantlar = [self.togri, *boshqa]
        random.shuffle(variantlar)
        self.tugmalar = {}
        for v in variantlar:
            self.tugmalar[v] = self.tugma(v, lambda v=v: self.tekshirish(v))
 
    def tekshirish(self, tanlov):
        if self.javob_berildi:
            return
        self.javob_berildi = True
 
        if tanlov == self.togri:
            self.ball += 1
        else:
            self.tugmalar[tanlov].config(bg=QIZIL, fg=FON)
        self.tugmalar[self.togri].config(bg=YASHIL, fg=FON)
 
        self.after(1000, self.keyingi)
 
    def keyingi(self):
        self.indeks += 1
        if self.indeks < len(self.savollar):
            self.korsatish()
        else:
            self.natija()
 
    def natija(self):
        self.tozalash()
        if self.ball >= 8:
            baho, rang = "A'lo!", YASHIL
        elif self.ball >= 5:
            baho, rang = "Yaxshi!", ASOSIY
        else:
            baho, rang = "Yana mashq qiling", QIZIL
 
        self.yozuv("Test tugadi", 20, MATN, 40)
        self.yozuv(f"{self.ball}/10", 48, rang)
        self.yozuv(baho, 16, rang, 20)
        self.tugma("Qayta boshlash", self.boshlash)
        self.tugma("Chiqish", self.destroy)
 
 
if __name__ == "__main__":
    TestApp().mainloop()
 
