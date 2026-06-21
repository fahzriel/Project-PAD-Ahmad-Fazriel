import customtkinter as ctk
from tkinter import ttk, messagebox
from datetime import datetime


class MahasiswaDashboard:

    def __init__(self, root, user, logout_callback):

        self.root = root
        self.user = user
        self.logout_callback = logout_callback

        self.root.configure(fg_color="#F4F7FE")

        # =========================
        # SIDEBAR
        # =========================

        sidebar = ctk.CTkFrame(
            root,
            width=260,
            corner_radius=0,
            fg_color="#1E293B"
        )
        sidebar.pack(side="left", fill="y")
        sidebar.pack_propagate(False)

        ctk.CTkLabel(
            sidebar,
            text="ABSENSIKU",
            font=("Segoe UI", 28, "bold"),
            text_color="white"
        ).pack(pady=(30, 40))

        menu_items = [
            "Dashboard",
            "Absen Masuk",
            "Absen Pulang",
            "Riwayat Absensi"
        ]

        for item in menu_items:

            ctk.CTkButton(
                sidebar,
                text=item,
                height=50,
                corner_radius=10,
                fg_color="transparent",
                hover_color="#334155",
                anchor="w",
                font=("Segoe UI", 14)
            ).pack(fill="x", padx=15, pady=6)

        ctk.CTkButton(
            sidebar,
            text="Logout",
            height=50,
            fg_color="#DC2626",
            hover_color="#B91C1C",
            font=("Segoe UI", 14, "bold"),
            command=logout_callback
        ).pack(side="bottom", fill="x", padx=15, pady=20)

        # =========================
        # CONTENT
        # =========================

        content = ctk.CTkFrame(
            root,
            fg_color="#F4F7FE",
            corner_radius=0
        )
        content.pack(fill="both", expand=True)

        # =========================
        # HEADER
        # =========================

        header = ctk.CTkFrame(
            content,
            fg_color="white",
            corner_radius=15,
            height=120
        )

        header.pack(
            fill="x",
            padx=30,
            pady=(25, 15)
        )

        ctk.CTkLabel(
            header,
            text=f"Selamat Datang, {user['nama']}",
            font=("Segoe UI", 30, "bold")
        ).pack(anchor="w", padx=25, pady=(18, 0))

        self.jam_label = ctk.CTkLabel(
            header,
            text="",
            font=("Segoe UI", 15)
        )
        self.jam_label.pack(anchor="w", padx=25)

        self.update_jam()

        # =========================
        # CARD STATISTIK
        # =========================

        card_container = ctk.CTkFrame(
            content,
            fg_color="transparent"
        )

        card_container.pack(
            fill="x",
            padx=30,
            pady=10
        )

        self.create_card(
            card_container,
            "Kehadiran",
            "20",
            "#22C55E",
            0
        )

        self.create_card(
            card_container,
            "Izin",
            "2",
            "#F59E0B",
            1
        )

        self.create_card(
            card_container,
            "Alpha",
            "1",
            "#EF4444",
            2
        )

        # =========================
        # BUTTON ABSENSI
        # =========================

        btn_frame = ctk.CTkFrame(
            content,
            fg_color="transparent"
        )

        btn_frame.pack(
            pady=20
        )

        ctk.CTkButton(
            btn_frame,
            text="ABSEN MASUK",
            width=250,
            height=55,
            corner_radius=12,
            fg_color="#22C55E",
            hover_color="#16A34A",
            font=("Segoe UI", 15, "bold"),
            command=self.absen_masuk
        ).grid(
            row=0,
            column=0,
            padx=10
        )

        ctk.CTkButton(
            btn_frame,
            text="ABSEN PULANG",
            width=250,
            height=55,
            corner_radius=12,
            fg_color="#F59E0B",
            hover_color="#D97706",
            font=("Segoe UI", 15, "bold"),
            command=self.absen_pulang
        ).grid(
            row=0,
            column=1,
            padx=10
        )

        # =========================
        # TABLE
        # =========================

        table_frame = ctk.CTkFrame(
            content,
            fg_color="white",
            corner_radius=15
        )

        table_frame.pack(
            fill="both",
            expand=True,
            padx=30,
            pady=(10, 25)
        )

        ctk.CTkLabel(
            table_frame,
            text="Riwayat Absensi",
            font=("Segoe UI", 20, "bold")
        ).pack(
            anchor="w",
            padx=20,
            pady=15
        )

        style = ttk.Style()

        style.theme_use("default")

        style.configure(
            "Treeview",
            rowheight=40,
            font=("Segoe UI", 11)
        )

        style.configure(
            "Treeview.Heading",
            font=("Segoe UI", 11, "bold")
        )

        tabel = ttk.Treeview(
            table_frame,
            columns=(
                "tanggal",
                "jam",
                "status"
            ),
            show="headings"
        )

        tabel.heading(
            "tanggal",
            text="Tanggal"
        )

        tabel.heading(
            "jam",
            text="Jam"
        )

        tabel.heading(
            "status",
            text="Status"
        )

        tabel.column(
            "tanggal",
            anchor="center"
        )

        tabel.column(
            "jam",
            anchor="center"
        )

        tabel.column(
            "status",
            anchor="center"
        )

        tabel.pack(
            fill="both",
            expand=True,
            padx=20,
            pady=(0, 20)
        )

        tabel.insert("", "end", values=("01-07-2026", "08:00", "Hadir"))
        tabel.insert("", "end", values=("02-07-2026", "08:01", "Hadir"))
        tabel.insert("", "end", values=("03-07-2026", "-", "Izin"))

    # =========================
    # CARD
    # =========================

    def create_card(self, parent, title, value, color, col):

        card = ctk.CTkFrame(
            parent,
            fg_color=color,
            corner_radius=18,
            height=150
        )

        card.grid(
            row=0,
            column=col,
            padx=10,
            sticky="nsew"
        )

        parent.grid_columnconfigure(
            col,
            weight=1
        )

        ctk.CTkLabel(
            card,
            text=title,
            text_color="white",
            font=("Segoe UI", 16, "bold")
        ).pack(
            pady=(25, 10)
        )

        ctk.CTkLabel(
            card,
            text=value,
            text_color="white",
            font=("Segoe UI", 40, "bold")
        ).pack()

    # =========================
    # JAM
    # =========================

    def update_jam(self):

        sekarang = datetime.now().strftime(
            "%A, %d %B %Y | %H:%M:%S"
        )

        self.jam_label.configure(
            text=sekarang
        )

        self.root.after(
            1000,
            self.update_jam
        )

    # =========================
    # ABSENSI
    # =========================

    def absen_masuk(self):
        messagebox.showinfo(
            "Absensi",
            "Absen Masuk Berhasil"
        )

    def absen_pulang(self):
        messagebox.showinfo(
            "Absensi",
            "Absen Pulang Berhasil"
        )