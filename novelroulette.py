import json
import os
import tkinter as tk
from tkinter import ttk, messagebox
from putar import putar_nol

FONTJUDUL = "Tempus Sans ITC"      # font judul default
FONT = "Arial"             # font default
BG = "#F5F1E8"          # latar jendela
AKSEN = "#0D639C"       # header dan tombol
KOTAK = "#C7E4FF"       # kotak hasil roulette


class Novel:
    def __init__(self, judul, penulis, mood):       
        self.judul = judul
        self.penulis = penulis
        self.mood = mood
        self.sudah_dibaca = False
        self.rating = 0

    def tandai_dibaca(self, rating):                
        self.sudah_dibaca = True
        self.rating = rating

    def batal_dibaca(self):                        
        self.sudah_dibaca = False
        self.rating = 0

    def teks(self):                                 
        return f"{self.judul} - {self.penulis}  ({self.mood})"

    def teks_dibaca(self):                          
        bintang = "★" * self.rating + "☆" * (5 - self.rating)
        return f"{bintang}  {self.rating}/5    {self.judul} - {self.penulis}"


# daftar mood sama novel
MOOD = ["Santai", "Haru", "Seru", "Butterfly", "Menantang", "Sedih"]

daftar_novel = [
    Novel("Little Women", "Louisa May Alcott", "Santai"),
    Novel("Hujan", "Tere Liye", "Haru"),
    Novel("Ily", "Tere Liye", "Haru"),
    Novel("Pride and Prejudice", "Jane Austen", "Santai"),
    Novel("Narnia The Lion, The Witch and The Wardrobe", "C.S. Lewis", "Seru"),
    Novel("Narnia Prince Caspian", "C.S. Lewis", "Menantang"),
    Novel("Narnia The Last Battle", "C.S. Lewis", "Sedih"),
    Novel("Alster Lake", "Auryn Vientania", "Butterfly"),
    Novel("Harry Potter and the Prisoner of Azkaban", "J.K. Rowling", "Seru"),
    Novel("Harry Potter and the Goblet of Fire", "J.K. Rowling", "Menantang"),
    Novel("Enola Holmes: The Peculiar Pink Fan", "Nancy Springer", "Seru"),
    Novel("Hello, Cello", "Nadia Ristivani", "Butterfly"),
    Novel("Tulisan Sastra", "Tenderlova", "Sedih"),
    Novel("Malioboro at Midnight", "Skysphire", "Butterfly"),
]


def simpan_data():
    data = []
    for n in daftar_novel:
        data.append([n.judul, n.penulis, n.mood, n.sudah_dibaca, n.rating])
    with open(FILE_DATA, "w", encoding="utf-8") as f:
        json.dump(data, f, indent=4, ensure_ascii=False)
        
FILE_DATA = os.path.join(os.path.dirname(os.path.abspath(__file__)), "riwayat.json")

def muat_data():
    if not os.path.exists(FILE_DATA):
        return
    with open(FILE_DATA, "r", encoding="utf-8") as f:
        data = json.load(f)
    daftar_novel.clear()
    for baris in data:
        n = Novel(baris[0], baris[1], baris[2])
        n.sudah_dibaca = baris[3]
        n.rating = baris[4]
        daftar_novel.append(n)

# novel belum dibaca 
def filter_novel(daftar, mood):
    hasil = []
    i = 0
    while i < len(daftar):                          
        n = daftar[i]
        if not n.sudah_dibaca and (mood == "Semua" or n.mood == mood):
            hasil.append(n)
        i += 1
    return hasil

# novel yang udah dibaca
def ambil_sudah_dibaca(daftar):
    hasil = []
    for n in daftar:
        if n.sudah_dibaca:
            hasil.append(n)
    return hasil


def hitung_rata_rating(daftar):
    total = 0
    for n in daftar:
        total += n.rating
    if len(daftar) == 0:
        return 0
    return total / len(daftar)


def komentar_rating(rata):
    if rata == 0:
        return "Oh, no. Don't let your novels gather dust!"
    elif rata >= 4:
        return "Sounds fun! Keep reading and exploring new stories."
    elif rata >= 3:
        return "Still fun though!"
    else:
        return "Maybe you should try a different genre or author yaw."


class Aplikasi:
    def __init__(self, root):
        self.root = root
        root.title("Novel Roulette")
        root.geometry("880x560")
        root.resizable(True, True)
        root.configure(bg=BG)
        self.terakhir = None                       

        # header 
        header = tk.Frame(root, bg=AKSEN)
        header.pack(fill="x")
        tk.Label(header, text="Novel Roulette", font=(FONTJUDUL, 22, "bold"),
                 bg=AKSEN, fg="white").pack(side="top", padx=20, pady=12)
        self.nav_sudah = tk.Button(header, text="Sudah Dibaca", font=(FONT, 10, "bold"),
                                   command=self.buka_sudah)
        self.nav_sudah.pack(side="right", padx=(4, 20))
        self.nav_beranda = tk.Button(header, text="Beranda", font=(FONT, 10, "bold"),
                                     command=self.buka_beranda)
        self.nav_beranda.pack(side="right", padx=4)

        self.konten = tk.Frame(root, bg=BG)         
        self.konten.pack(fill="both", expand=True)

        self.buka_halaman("beranda")

    # buat pindah halaman
    def buka_beranda(self):
        self.buka_halaman("beranda")

    def buka_sudah(self):
        self.buka_halaman("sudah")

    def buka_halaman(self, nama):
        for widget in self.konten.winfo_children():    
            widget.destroy()

        if nama == "beranda":                           
            self.halaman_beranda()
            self.nav_beranda.config(bg="white", fg=AKSEN)       
            self.nav_sudah.config(bg=AKSEN, fg="white")
        else:
            self.halaman_sudah()
            self.nav_sudah.config(bg="white", fg=AKSEN)
            self.nav_beranda.config(bg=AKSEN, fg="white")

    # halaman beranda
    def halaman_beranda(self):
        kiri = tk.Frame(self.konten, bg=BG)         
        kiri.pack(side="left", fill="y", padx=20, pady=20)
        kanan = tk.Frame(self.konten, bg=BG)       
        kanan.pack(side="left", fill="both", expand=True, padx=(0, 20), pady=20)

        # buat bagian roulette
        tk.Label(kiri, text="Putar Roulette", font=(FONT, 13, "bold"), bg=BG).pack(anchor="w")
        tk.Label(kiri, text="Mood kamu:", font=(FONT, 10), bg=BG).pack(anchor="w", pady=(6, 0))
        self.combo_mood = ttk.Combobox(kiri, values=["Semua"] + MOOD, state="readonly", width=24)
        self.combo_mood.current(0)
        self.combo_mood.pack(anchor="w")
        tk.Button(kiri, text="Spin!", bg=AKSEN, fg="white", font=(FONT, 10, "bold"),
                  command=self.putar).pack(anchor="w", pady=8)
        self.label_hasil = tk.Label(kiri, text="Yay, Let's Spin!", font=(FONT, 12, "bold"),
                                    bg=KOTAK, width=26, height=3, wraplength=210)
        self.label_hasil.pack(anchor="w")
        
        # buat bagian tambah novel
        tk.Label(kiri, text="Tambah Novel", font=(FONT, 13, "bold"),
                 bg=BG).pack(anchor="w", pady=(25, 0))
        tk.Label(kiri, text="Judul:", font=(FONT, 10), bg=BG).pack(anchor="w", pady=(6, 0))
        self.entry_judul = tk.Entry(kiri, width=28)
        self.entry_judul.pack(anchor="w")
        tk.Label(kiri, text="Penulis:", font=(FONT, 10), bg=BG).pack(anchor="w", pady=(6, 0))
        self.entry_penulis = tk.Entry(kiri, width=28)
        self.entry_penulis.pack(anchor="w")
        tk.Label(kiri, text="Cocok untuk mood:", font=(FONT, 10), bg=BG).pack(anchor="w", pady=(6, 0))
        self.combo_mood_tambah = ttk.Combobox(kiri, values=MOOD, state="readonly", width=24)
        self.combo_mood_tambah.current(0)
        self.combo_mood_tambah.pack(anchor="w")
        tk.Button(kiri, text="Tambah ke Rak", bg=AKSEN, fg="white", font=(FONT, 10, "bold"),
                  command=self.tambah_novel).pack(anchor="w", pady=8)

       # buat belum dibaca sama rating
        tk.Label(kanan, text="Belum Dibaca", font=(FONT, 13, "bold"), bg=BG).pack(anchor="w")
        self.listbox = tk.Listbox(kanan, font=(FONT, 10), height=16, width=60,
                                  selectbackground=AKSEN, exportselection=False)
        self.listbox.pack(fill="both", expand=True, pady=6)
        self.label_jumlah = tk.Label(kanan, text="", font=(FONT, 10), bg=BG)
        self.label_jumlah.pack(anchor="w")

        frame_aksi = tk.Frame(kanan, bg=BG)
        frame_aksi.pack(anchor="w", pady=8)
        tk.Label(frame_aksi, text="Rating (1-5):", font=(FONT, 10), bg=BG).pack(side="left")
        self.combo_rating = ttk.Combobox(frame_aksi, values=["1", "2", "3", "4", "5"],
                                         state="readonly", width=4)
        self.combo_rating.current(4)
        self.combo_rating.pack(side="left", padx=8)
        tk.Button(frame_aksi, text="Tandai Sudah Dibaca", bg=AKSEN, fg="white",
                  font=(FONT, 10, "bold"), command=self.tandai_dibaca).pack(side="left")

        self.perbarui_daftar()

   
    def perbarui_daftar(self):
        self.novel_belum = filter_novel(daftar_novel, "Semua")
        self.listbox.delete(0, tk.END)
        for n in self.novel_belum:
            self.listbox.insert(tk.END, n.teks())
        self.label_jumlah.config(text=f"{len(self.novel_belum)} novel menunggu untuk dibaca")

    def putar(self):
        hasil = filter_novel(daftar_novel, self.combo_mood.get())
        putar_nol(self, hasil)
        
    def tambah_novel(self):
        judul = self.entry_judul.get().strip()
        penulis = self.entry_penulis.get().strip()
        if judul == "":
            messagebox.showerror("Error", "Judul tidak boleh kosong!")
            return
        if penulis == "":
            penulis = "Tidak diketahui"
        daftar_novel.append(Novel(judul, penulis, self.combo_mood_tambah.get()))
        simpan_data()
        self.entry_judul.delete(0, tk.END)
        self.entry_penulis.delete(0, tk.END)
        self.perbarui_daftar()    
        

    def tandai_dibaca(self):
        pilihan = self.listbox.curselection()
        if len(pilihan) == 0:
            messagebox.showwarning("Peringatan", "Pilih novel di daftar dulu ya!")
            return
        novel = self.novel_belum[pilihan[0]]
        novel.tandai_dibaca(int(self.combo_rating.get()))
        simpan_data()
        messagebox.showinfo("Tercatat", f'"{novel.judul}" pindah ke halaman Sudah Dibaca.')
        self.label_hasil.config(text="Spin Lagi!")
        self.terakhir = None
        self.perbarui_daftar()

    # halaman sudah dibaca
    def halaman_sudah(self):
        tk.Label(self.konten, text="Novel yang Sudah Dibaca", font=(FONT, 15, "bold"),
                 bg=BG).pack(anchor="w", padx=30, pady=(20, 0))
        self.label_stat = tk.Label(self.konten, text="", font=(FONT, 10), bg=BG)
        self.label_stat.pack(anchor="w", padx=30, pady=(2, 0))

        self.listbox_sudah = tk.Listbox(self.konten, font=(FONT, 11), height=14,
                                        selectbackground=AKSEN, exportselection=False)
        self.listbox_sudah.pack(fill="both", expand=True, padx=30, pady=10)

        tk.Button(self.konten, text="Kembalikan ke Rak", bg=AKSEN, fg="white",
                  font=(FONT, 10, "bold"), command=self.kembalikan).pack(anchor="w", padx=30, pady=(0, 20))

        self.perbarui_sudah()

      
    def perbarui_sudah(self):
        self.novel_sudah = ambil_sudah_dibaca(daftar_novel)
        self.listbox_sudah.delete(0, tk.END)
        for n in self.novel_sudah:
            self.listbox_sudah.insert(tk.END, n.teks_dibaca())

        rata = hitung_rata_rating(self.novel_sudah)
        self.label_stat.config(text=f"{len(self.novel_sudah)} novel   |   "
                                    f"Rata-rata rating: {rata:.1f}   |   {komentar_rating(rata)}")

    def kembalikan(self):
        pilihan = self.listbox_sudah.curselection()
        if len(pilihan) == 0:
            messagebox.showwarning("Peringatan", "Pilih novel di daftar dulu ya!")
            return
        self.novel_sudah[pilihan[0]].batal_dibaca()
        simpan_data()
        self.perbarui_sudah()
    
if __name__ == "__main__":
    muat_data()
    root = tk.Tk()
    app = Aplikasi(root)
    root.mainloop()