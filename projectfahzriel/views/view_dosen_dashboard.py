import customtkinter as ctk
from tkinter import ttk
from datetime import datetime


class DosenDashboard:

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
            fg_color="#0F172A"
        )
        sidebar.pack(side="left", fill="y")
        sidebar.pack_propagate(False)

        ctk.CTkLabel(
            sidebar,
            text="DOSEN PANEL",
            font=("Segoe UI", 28, "bold"),
            text_color="white"
        ).pack(pady=(30, 40))

        menu_items = [
            "Dashboard",
            "Data Mahasiswa",
            "Rekap Absensi",
            "Laporan"
        ]

        for item in menu_items:

            ctk.CTkButton(
                sidebar,
                text=item,
                height=50,
                corner_radius=10,
                fg_color="transparent",
                hover_color="#1E293B",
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
            "Total Mahasiswa",
            "120",
            "#2563EB",
            0
        )

        self.create_card(
            card_container,
            "Hadir Hari Ini",
            "95",
            "#22C55E",
            1
        )

        self.create_card(
            card_container,
            "Tidak Hadir",
            "25",
            "#EF4444",
            2
        )

        self.create_card(
            card_container,
            "Persentase",
            "79%",
            "#7C3AED",
            3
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
            text="Rekap Absensi Mahasiswa",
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
                "nim",
                "nama",
                "status"
            ),
            show="headings"
        )

        tabel.heading(
            "nim",
            text="NIM"
        )

        tabel.heading(
            "nama",
            text="Nama Mahasiswa"
        )

        tabel.heading(
            "status",
            text="Status"
        )

        tabel.column(
            "nim",
            anchor="center",
            width=180
        )

        tabel.column(
            "nama",
            anchor="w",
            width=350
        )

        tabel.column(
            "status",
            anchor="center",
            width=150
        )

        tabel.pack(
            fill="both",
            expand=True,
            padx=20,
            pady=(0, 20)
        )

        data = [
            ("221011400001", "Ahmad", "Hadir"),
            ("221011400002", "Budi", "Izin"),
            ("221011400003", "Citra", "Alpha"),
            ("221011400004", "Dewi", "Hadir"),
            ("221011400005", "Rina", "Hadir"),
            ("221011400006", "Yoga", "Izin")
        ]

        for row in data:
            tabel.insert("", "end", values=row)

    # =========================
    # CARD
    # =========================

    def create_card(
        self,
        parent,
        title,
        value,
        color,
        col
    ):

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
            font=("Segoe UI", 38, "bold")
        ).pack()

    # =========================
    # JAM REALTIME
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