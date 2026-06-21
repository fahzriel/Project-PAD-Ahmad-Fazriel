import customtkinter as ctk
from tkinter import messagebox
from model.model_user import User

class LoginView:

    def __init__(self, root, login_callback):

        self.root = root
        self.login_callback = login_callback

        # Bersihkan window
        for widget in root.winfo_children():
            widget.destroy()

        # Warna background
        self.root.configure(fg_color="#EEF4FF")

        # ==========================
        # CONTAINER
        # ==========================

        container = ctk.CTkFrame(
            root,
            fg_color="transparent"
        )
        container.pack(expand=True)

        # ==========================
        # CARD LOGIN
        # ==========================

        card = ctk.CTkFrame(
            container,
            width=500,
            height=580,
            corner_radius=25,
            fg_color="#FFFFFF"
        )

        card.pack(padx=20, pady=20)
        card.pack_propagate(False)

        # ==========================
        # LOGO
        # ==========================

        logo = ctk.CTkLabel(
            card,
            text="🎓",
            font=("Segoe UI Emoji", 50)
        )
        logo.pack(pady=(30, 5))

        title = ctk.CTkLabel(
            card,
            text="ABSENSIKU",
            font=("Segoe UI", 32, "bold"),
            text_color="#2563EB"
        )
        title.pack()

        subtitle = ctk.CTkLabel(
            card,
            text="Smart Attendance System",
            font=("Segoe UI", 14),
            text_color="gray"
        )
        subtitle.pack(pady=(0, 30))

        # ==========================
        # USERNAME
        # ==========================

        user_label = ctk.CTkLabel(
            card,
            text="Username",
            font=("Segoe UI", 14, "bold")
        )
        user_label.pack(anchor="w", padx=40)

        self.username = ctk.CTkEntry(
            card,
            width=400,
            height=45,
            corner_radius=12,
            placeholder_text="Masukkan username"
        )
        self.username.pack(pady=(5, 20))

        # ==========================
        # PASSWORD
        # ==========================

        pass_label = ctk.CTkLabel(
            card,
            text="Password",
            font=("Segoe UI", 14, "bold")
        )
        pass_label.pack(anchor="w", padx=40)

        self.password = ctk.CTkEntry(
            card,
            width=400,
            height=45,
            corner_radius=12,
            show="*",
            placeholder_text="Masukkan password"
        )
        self.password.pack(pady=(5, 30))

        # ==========================
        # BUTTON LOGIN
        # ==========================

        login_btn = ctk.CTkButton(
            card,
            text="🚀 LOGIN SEKARANG",
            width=400,
            height=50,
            corner_radius=15,
            fg_color="#2563EB",
            hover_color="#1D4ED8",
            font=("Segoe UI", 15, "bold"),
            command=self.login
        )
        login_btn.pack()

        # ==========================
        # INFO BOX
        # ==========================

        info = ctk.CTkFrame(
            card,
            fg_color="#F8FAFC",
            corner_radius=15
        )
        info.pack(
            fill="x",
            padx=35,
            pady=30
        )

        ctk.CTkLabel(
            info,
            text="📚 Sistem Absensi Mahasiswa",
            font=("Segoe UI", 13, "bold"),
            text_color="#334155"
        ).pack(pady=(10, 0))

        ctk.CTkLabel(
            info,
            text="Login sebagai Mahasiswa atau Dosen",
            font=("Segoe UI", 11),
            text_color="gray"
        ).pack(pady=(0, 10))

        # ==========================
        # FOOTER
        # ==========================

        footer = ctk.CTkLabel(
            card,
            text="© 2026 Universitas",
            text_color="gray"
        )
        footer.pack(side="bottom", pady=20)

    def login(self):

        username = self.username.get()
        password = self.password.get()

        user = User.login(username, password)

        if user:
            self.login_callback(user)

        else:
            messagebox.showerror(
                "Login Gagal",
                "Username atau Password Salah!"
            )