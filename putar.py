import random
from tkinter import messagebox


# milih satu novel acak yang beda beda
def putar_roulette(hasil, terakhir):
    while True:                                     
        pilihan = random.choice(hasil)             
        if len(hasil) == 1 or pilihan is not terakhir:    
            break
    return pilihan


# app = objek Aplikasi, hasil = daftar novel sesuai mood
def putar_nol(app, hasil):
    if len(hasil) == 0:
        messagebox.showinfo("Novel Roulette", "Tidak ada novel tersisa untuk mood ini.")
        return
    pilihan = putar_roulette(hasil, app.terakhir)
    app.terakhir = pilihan
    app.label_hasil.config(text=f"{pilihan.judul}\n{pilihan.penulis}")

    index = app.novel_belum.index(pilihan)
    app.listbox.selection_clear(0, "end")
    app.listbox.selection_set(index)
    app.listbox.see(index)