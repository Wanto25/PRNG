import tkinter as tk
from tkinter import messagebox
import customtkinter as ctk

# Mengatur tampilan global
ctk.set_appearance_mode("System")
ctk.set_default_color_theme("blue")

class LCGApp(ctk.CTk):
    def __init__(self):
        super().__init__()
        import os
        import sys

        self.title("Pembangkit bilangan acak semu")
        
        def resource_path(relative_path):
            try:
                base_path = sys._MEIPASS
            except Exception:
                base_path = os.path.dirname(os.path.abspath(__file__))
            return os.path.join(base_path, relative_path)
        
        icon_path = resource_path("dice_icon.ico")
        if os.path.exists(icon_path):
            self.wm_iconbitmap(icon_path)

        self.geometry("600x550")
        self.minsize(550, 500)

        # Buat agar isi jendela mengisi ke semua area
        self.grid_rowconfigure(0, weight=1)
        self.grid_columnconfigure(0, weight=1)

        # Inisialisasi frame
        self.menu_frame = MainMenuFrame(self, self.start_loading)
        self.lcg_frame = LCGGeneratorFrame(self, self.show_menu)
        self.loading_frame = None

        # Tampilkan menu utama saat awal
        self.menu_frame.grid(row=0, column=0, sticky="nsew")

    def start_loading(self):
        # Sembunyikan menu
        self.menu_frame.grid_forget()
        
        # Tampilkan frame loading
        self.loading_frame = ctk.CTkFrame(self, fg_color="transparent")
        self.loading_frame.grid(row=0, column=0, sticky="nsew")
        self.loading_frame.grid_rowconfigure(0, weight=1)
        self.loading_frame.grid_rowconfigure(2, weight=1)
        self.loading_frame.grid_columnconfigure(0, weight=1)

        self.loading_label = ctk.CTkLabel(self.loading_frame, text="Memuat Generator...\nMohon Tunggu", font=ctk.CTkFont(size=22, weight="bold"))
        self.loading_label.grid(row=1, column=0)

        # Simulasi delay menggunakan after (1.5 detik)
        self.after(1500, self.show_generator)

    def show_generator(self):
        if self.loading_frame:
            self.loading_frame.grid_forget()
            self.loading_frame.destroy()
            self.loading_frame = None
        self.lcg_frame.grid(row=0, column=0, sticky="nsew")

    def show_menu(self):
        # Sembunyikan generator dan kembali ke menu
        self.lcg_frame.grid_forget()
        self.menu_frame.grid(row=0, column=0, sticky="nsew")


class MainMenuFrame(ctk.CTkFrame):
    def __init__(self, master, start_callback):
        super().__init__(master, fg_color="transparent")
        self.start_callback = start_callback
        
        # Pusatkan konten
        self.grid_rowconfigure(0, weight=1)
        self.grid_rowconfigure(4, weight=1)
        self.grid_columnconfigure(0, weight=1)

        self.title_label = ctk.CTkLabel(self, text="Menu Utama LCG", font=ctk.CTkFont(size=32, weight="bold"))
        self.title_label.grid(row=1, column=0, pady=(0, 40))

        # Tombol Mulai
        self.btn_start = ctk.CTkButton(self, text="Mulai", font=ctk.CTkFont(size=18, weight="bold"), height=50, width=200, command=self.start_callback)
        self.btn_start.grid(row=2, column=0, pady=10)

        # Tombol Keluar (Warna Merah)
        self.btn_exit = ctk.CTkButton(self, text="Keluar", font=ctk.CTkFont(size=18, weight="bold"), height=50, width=200, fg_color="#C8504B", hover_color="#8c332e", command=self.exit_app)
        self.btn_exit.grid(row=3, column=0, pady=10)

    def exit_app(self):
        # Transisi animasi keluar
        self.title_label.grid_forget()
        self.btn_start.grid_forget()
        self.btn_exit.grid_forget()
        
        bye_label = ctk.CTkLabel(self, text="Terima kasih, sampai jumpa!", font=ctk.CTkFont(size=24, weight="bold"))
        bye_label.grid(row=2, column=0)
        
        # Tutup aplikasi secara otomatis setelah 1.5 detik
        self.after(1500, self.master.destroy)


class LCGGeneratorFrame(ctk.CTkFrame):
    def __init__(self, master, back_callback):
        super().__init__(master, fg_color="transparent")
        self.back_callback = back_callback

        # Konfigurasi layout grid
        self.grid_columnconfigure(0, weight=1)
        self.grid_columnconfigure(1, weight=1)
        self.grid_rowconfigure(8, weight=1)

        # Tombol Kembali
        self.back_btn = ctk.CTkButton(self, text="< Kembali ke Menu Utama", font=ctk.CTkFont(weight="bold"), width=150, fg_color="gray", hover_color="#4f4f4f", command=self.back_callback)
        self.back_btn.grid(row=0, column=0, padx=20, pady=(15, 0), sticky="w")

        # Label Judul
        self.title_label = ctk.CTkLabel(self, text="Pembangkit Bilangan Acak Semu (LCG)", font=ctk.CTkFont(size=20, weight="bold"))
        self.title_label.grid(row=1, column=0, columnspan=2, padx=20, pady=(10, 15))

        # Kolom Input
        self.entry_m = self.create_input_row("Modulus (m) [Syarat: m > 0] :", 2)
        self.entry_a = self.create_input_row("Multiplier (a) [Syarat: 0 <= a < m] :", 3)
        self.entry_c = self.create_input_row("Increment (c) [Syarat: 0 <= c < m] :", 4)
        self.entry_x0 = self.create_input_row("Seed Awal (X0) [Syarat: 0 <= X0 < m] :", 5)
        self.entry_n = self.create_input_row("Batas Iterasi (n) [Syarat: n >= 0] :", 6)

        # Tombol Generate
        self.generate_btn = ctk.CTkButton(self, text="Hitung / Generate", font=ctk.CTkFont(weight="bold"), command=self.generate_lcg)
        self.generate_btn.grid(row=7, column=0, columnspan=2, padx=20, pady=20)

        # Text Box Scrollable untuk Hasil
        self.result_textbox = ctk.CTkTextbox(self, width=500, height=200, font=ctk.CTkFont(family="Courier New", size=14))
        self.result_textbox.grid(row=8, column=0, columnspan=2, padx=20, pady=(0, 20), sticky="nsew")
        self.result_textbox.configure(state="disabled")

    def create_input_row(self, label_text, row_num):
        label = ctk.CTkLabel(self, text=label_text, font=ctk.CTkFont(size=14))
        label.grid(row=row_num, column=0, padx=20, pady=8, sticky="e")
        entry = ctk.CTkEntry(self, width=200, font=ctk.CTkFont(size=14))
        entry.grid(row=row_num, column=1, padx=20, pady=8, sticky="w")
        return entry

    def generate_lcg(self):
        try:
            m = int(self.entry_m.get())
            a = int(self.entry_a.get())
            c = int(self.entry_c.get())
            x0 = int(self.entry_x0.get())
            n_max = int(self.entry_n.get())

            if m <= 0:
                messagebox.showerror("Validation Error", "Modulus (m) harus angka positif lebih besar dari 0.")
                return
            if not (0 <= a < m):
                messagebox.showerror("Validation Error", f"Multiplier (a) harus dalam rentang [0, {m-1}].")
                return
            if not (0 <= c < m):
                messagebox.showerror("Validation Error", f"Increment (c) harus dalam rentang [0, {m-1}].")
                return
            if not (0 <= x0 < m):
                messagebox.showerror("Validation Error", f"Seed Awal (X0) harus dalam rentang [0, {m-1}].")
                return
            if n_max < 0:
                messagebox.showerror("Validation Error", "Batas iterasi (n) harus bernilai 0 atau lebih.")
                return

            self.result_textbox.configure(state="normal")
            self.result_textbox.delete("0.0", "end")

            output = f"Persamaan : X_n = ({a} * X_n-1 + {c}) mod {m}\n"
            output += f"Nilai Awal: X_0 = {x0}\n"
            output += "-" * 40 + "\n"
            output += f"{'n'.center(15)} | {'X_n'.center(20)}\n"
            output += "-" * 40 + "\n"

            x = x0
            output += f"{0:^15} | {x:^20}\n"

            for n in range(1, n_max + 1):
                x = (a * x + c) % m
                output += f"{n:^15} | {x:^20}\n"

            self.result_textbox.insert("0.0", output)
            self.result_textbox.configure(state="disabled")

        except ValueError:
            messagebox.showerror("Input Error", "Kesalahan Input!\nPastikan semua kolom telah diisi dengan angka bulat (integer), bukan huruf atau kosong.")

if __name__ == "__main__":
    app = LCGApp()
    app.mainloop()
