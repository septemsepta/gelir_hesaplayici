import tkinter as tk
from tkinter import ttk, messagebox

# -----------------------------
# Temel veri
# -----------------------------
gunler = ["Pazartesi", "Salı", "Çarşamba", "Perşembe", "Cuma", "Cumartesi", "Pazar"]
gun_kisaltmalar = {
    "pzt": "Pazartesi",
    "salı": "Salı", "sal": "Salı",
    "çrş": "Çarşamba",
    "prş": "Perşembe", "prs": "Perşembe",
    "cum": "Cuma",
    "cmt": "Cumartesi",
    "pzr": "Pazar"
}
aylar = {
    "Ocak": 31, "Şubat": 28, "Mart": 31, "Nisan": 30,
    "Mayıs": 31, "Haziran": 30, "Temmuz": 31, "Ağustos": 31,
    "Eylül": 30, "Ekim": 31, "Kasım": 30, "Aralık": 31
}
aySayilar = {str(i+1): a for i, a in enumerate(aylar.keys())}
ay_normalizasyon = {a.lower(): a for a in aylar.keys()}

# -----------------------------
# Global değişkenler
# -----------------------------
n = 0
y = ""
gun_index = 0
gun_sayisi = 0
toplam = 0
gunluk_kayitlar = []

# -----------------------------
# Fonksiyonlar
# -----------------------------
def cik():
    root.quit()

def baslat():
    global n, y, gun_index, gun_sayisi, toplam, gunluk_kayitlar
    
    try:
        n = int(entry_tarih.get())
        t = entry_gun.get().lower()
        y = entry_ay.get().lower()
        gun_sayisi = int(entry_hesap.get())
    except:
        messagebox.showerror("Hata", "Lütfen girdilerinizi gözden geçirin.")
        return

    if t in gun_kisaltmalar:
        t = gun_kisaltmalar[t]
    else:
        t = t.capitalize()
    
    if y in ay_normalizasyon:
        y = ay_normalizasyon[y]
    elif y in aySayilar:
        y = aySayilar.get(y)
    else:
        y = y.capitalize()
    
    if t not in gunler or y not in aylar:
        messagebox.showerror("Hata", "Geçerli gün/ay girin.")
        return

    gun_index = gunler.index(t)
    toplam = 0
    gunluk_kayitlar.clear()

    label_info.config(text=f"Tarih: {n} {y} {gunler[gun_index]}")
    entry_kazanc.delete(0, tk.END)
    entry_gider.delete(0, tk.END)

def kaydet():
    global n, y, gun_index, gun_sayisi, toplam, gunluk_kayitlar

    try:
        money = int(entry_kazanc.get())
    except:
        messagebox.showerror("Hata", "Lütfen geçerli bir sayı girin.")
        return

    gider_text = entry_gider.get().strip()
    if gider_text == "":
        gider = 0
    else:
        try:
            gider = int(gider_text)
        except:
            messagebox.showerror("Hata", "Gider olarak sayı girmelisiniz.")
            return

    net = money - gider
    toplam += net

    gunluk_kayitlar.append([f"{n} {y}", gunler[gun_index], money, gider, net])
    gun_sayisi -= 1

    if gun_sayisi == 0:
        show_results()
        return

    n += 1
    gun_index = (gun_index + 1) % 7

    if n > aylar[y]:
        n = 1
        ay_index = list(aylar.keys()).index(y)
        y = list(aylar.keys())[(ay_index + 1) % 12]

    label_info.config(text=f"Tarih: {n} {y} {gunler[gun_index]}")
    entry_kazanc.delete(0, tk.END)
    entry_gider.delete(0, tk.END)

def show_results():
    result_win = tk.Toplevel(root)
    result_win.title("Sonuçlar")
    result_win.configure(bg="#1e1e1e")

    ttk.Style().configure("Treeview", background="#2e2e2e", foreground="#c678dd",
                          fieldbackground="#2e2e2e")
    
    tk.Label(result_win, text=f"Toplam Kazanç: {toplam} tl", fg="#c678dd", bg="#1e1e1e",
             font=("Arial", 12, "bold")).pack(pady=10)

    cols = ("Tarih", "Gün", "Gelir", "Gider", "Net")
    tree = ttk.Treeview(result_win, columns=cols, show="headings", height=5)
    for col in cols:
        tree.heading(col, text=col)
        tree.column(col, width=80)
    for kayit in gunluk_kayitlar:
        tree.insert("", tk.END, values=kayit)
    tree.pack(padx=10, pady=10)

    btn = tk.Button(result_win, text="Çıkış", command=root.quit, bg="#e06c75", fg="white",
                    font=("Arial", 11, "bold"), relief="flat")
    btn.pack(pady=10)

    # Hover efekti
    btn.bind("<Enter>", lambda e: btn.config(bg="#d9534f"))
    btn.bind("<Leave>", lambda e: btn.config(bg="#e06c75"))

# -----------------------------
# GUI
# -----------------------------
root = tk.Tk()
root.title("Gelir Hesaplayıcı")
root.configure(bg="#1e1e1e")
root.geometry("450x350")

# Fontlar ve renkler
label_font = ("Arial", 11, "bold")
entry_font = ("Arial", 11)
yazi_rengi = "#c678dd"  # lila

def create_hover_button(parent, text, command, x, y, width=0.25, color="#61afef"):
    btn = tk.Button(parent, text=text, command=command, bg=color, fg="white",
                    font=("Arial", 11, "bold"), relief="flat")
    btn.place(relx=x, rely=y, anchor="center", relwidth=width)
    # Hover efekti
    btn.bind("<Enter>", lambda e: btn.config(bg="#98c379" if color=="#61afef" else "#d9534f"))
    btn.bind("<Leave>", lambda e: btn.config(bg=color))
    return btn

# Entry ve Label
tk.Label(root, text="Bugün Ayın Kaçı?", fg=yazi_rengi, bg="#1e1e1e", font=label_font).place(relx=0.05, rely=0.05)
entry_tarih = tk.Entry(root, font=entry_font)
entry_tarih.place(relx=0.5, rely=0.05, relwidth=0.4)

tk.Label(root, text="Günlerden Ne?", fg=yazi_rengi, bg="#1e1e1e", font=label_font).place(relx=0.05, rely=0.15)
entry_gun = tk.Entry(root, font=entry_font)
entry_gun.place(relx=0.5, rely=0.15, relwidth=0.4)

tk.Label(root, text="Peki Hangi Aydayız?", fg=yazi_rengi, bg="#1e1e1e", font=label_font).place(relx=0.05, rely=0.25)
entry_ay = tk.Entry(root, font=entry_font)
entry_ay.place(relx=0.5, rely=0.25, relwidth=0.4)

tk.Label(root, text="Kaç Günlük Hesap Yapılsın?", fg=yazi_rengi, bg="#1e1e1e", font=("Arial", 11, "bold")).place(relx=0.03, rely=0.35)
entry_hesap = tk.Entry(root, font=entry_font)
entry_hesap.place(relx=0.5, rely=0.35, relwidth=0.4)

create_hover_button(root, "Başla", baslat, 0.5, 0.5)

label_info = tk.Label(root, text="Başla'ya Bas!", fg=yazi_rengi, bg="#1e1e1e", font=("Arial", 11, "bold"))
label_info.place(relx=0.5, rely=0.6, anchor="center")

tk.Label(root, text="Gelir", fg=yazi_rengi, bg="#1e1e1e", font=label_font).place(relx=0.05, rely=0.65)
entry_kazanc = tk.Entry(root, font=entry_font)
entry_kazanc.place(relx=0.5, rely=0.65, relwidth=0.4)

tk.Label(root, text="Gider (isteğe bağlı)", fg=yazi_rengi, bg="#1e1e1e", font=label_font).place(relx=0.05, rely=0.75)
entry_gider = tk.Entry(root, font=entry_font)
entry_gider.place(relx=0.5, rely=0.75, relwidth=0.4)

# Kaydet ve Çıkış butonları
create_hover_button(root, "Kaydet", kaydet, 0.35, 0.92, color="#98c379")
create_hover_button(root, "Çıkış", cik, 0.65, 0.92, color="#e06c75")

root.mainloop()
