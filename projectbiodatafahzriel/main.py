import customtkinter as ctk
from PIL import Image

# ==========================
# SETTING
# ==========================
ctk.set_appearance_mode("light")
ctk.set_default_color_theme("blue")

app = ctk.CTk()
app.title("Biodata Mahasiswa")
app.geometry("1200x900")
app.minsize(900, 700)

# ==========================
# WARNA
# ==========================
BG = "#EAF4FF"
CARD = "#FFFFFF"
CARD2 = "#F8FAFC"
ACCENT = "#3B82F6"
TEXT = "#1E293B"
SUBTEXT = "#64748B"

app.configure(fg_color=BG)

# ==========================
# SCROLLABLE CONTAINER
# ==========================
container = ctk.CTkScrollableFrame(
    app,
    fg_color="transparent"
)

container.pack(
    fill="both",
    expand=True,
    padx=20,
    pady=20
)

# ==========================
# CARD UTAMA
# ==========================
card = ctk.CTkFrame(
    container,
    width=850,
    fg_color=CARD,
    corner_radius=30
)

card.pack(pady=20)

# ==========================
# HEADER
# ==========================
header = ctk.CTkFrame(
    card,
    height=120,
    fg_color="#60A5FA",
    corner_radius=30
)

header.pack(fill="x", padx=15, pady=15)

ctk.CTkLabel(
    header,
    text="BIODATA MAHASISWA",
    font=("Segoe UI", 30, "bold"),
    text_color="white"
).pack(expand=True)

# ==========================
# FOTO
# ==========================
try:
    profile_img = ctk.CTkImage(
        light_image=Image.open("foto.png"),
        dark_image=Image.open("foto.png"),
        size=(220, 220)
    )

    foto = ctk.CTkLabel(
        card,
        image=profile_img,
        text=""
    )

except:
    foto = ctk.CTkLabel(
        card,
        text="AF",
        width=220,
        height=220,
        corner_radius=110,
        fg_color=ACCENT,
        text_color="white",
        font=("Segoe UI", 60, "bold")
    )

foto.pack(pady=(20, 10))

# ==========================
# NAMA
# ==========================
ctk.CTkLabel(
    card,
    text="Ahmad Fazriel",
    font=("Segoe UI", 34, "bold"),
    text_color=TEXT
).pack()

ctk.CTkLabel(
    card,
    text="Mahasiswa Teknik Informatika",
    font=("Segoe UI", 16),
    text_color=SUBTEXT
).pack(pady=(0, 20))

# ==========================
# BIODATA
# ==========================
info = ctk.CTkFrame(
    card,
    fg_color=CARD2,
    corner_radius=20
)

info.pack(
    fill="x",
    padx=40,
    pady=10
)

data = [
    ("👤 Nama Lengkap", "Ahmad Fazriel"),
    ("🎓 NIM", "23260052"),
    ("💻 Program Studi", "Teknik Informatika"),
    ("🏢 Fakultas", "Fakultas Teknologi Informasi"),
    ("🏫 Universitas", "Universitas Nahdlatul Ulama Indonesia"),
    ("🎂 Tempat, Tanggal Lahir", "Jakarta, 16 Mei 2004"),
    ("👨 Jenis Kelamin", "Laki-Laki"),
    ("📍 Alamat", "Tangerang, Banten"),
    ("📧 Email", "fahzriel@email.com"),
    ("📱 Nomor Telepon", "081122334455"),
    ("🎮 Hobi", "Coding, Gaming, Hiking")
]

for label, value in data:

    row = ctk.CTkFrame(
        info,
        fg_color="transparent"
    )

    row.pack(
        fill="x",
        padx=20,
        pady=8
    )

    ctk.CTkLabel(
        row,
        text=label,
        width=250,
        anchor="w",
        font=("Segoe UI", 14, "bold"),
        text_color=TEXT
    ).pack(side="left")

    ctk.CTkLabel(
        row,
        text=value,
        anchor="w",
        font=("Segoe UI", 14),
        text_color=TEXT
    ).pack(side="left")

# ==========================
# TENTANG SAYA
# ==========================
about = ctk.CTkFrame(
    card,
    fg_color=CARD2,
    corner_radius=20
)

about.pack(
    fill="x",
    padx=40,
    pady=15
)

ctk.CTkLabel(
    about,
    text="Tentang Saya",
    text_color=ACCENT,
    font=("Segoe UI", 20, "bold")
).pack(
    anchor="w",
    padx=20,
    pady=(15, 5)
)

ctk.CTkLabel(
    about,
    text="""
Saya adalah mahasiswa Teknik Informatika yang memiliki minat
pada bidang pengembangan web, machine learning, basis data,
dan teknologi informasi. Saya senang mempelajari teknologi baru
serta mengembangkan kemampuan untuk menciptakan solusi digital
yang bermanfaat.
""",
    justify="left",
    wraplength=700,
    font=("Segoe UI", 13),
    text_color=TEXT
).pack(
    anchor="w",
    padx=20,
    pady=(0, 15)
)

# ==========================
# RIWAYAT PENDIDIKAN
# ==========================
edu = ctk.CTkFrame(
    card,
    fg_color=CARD2,
    corner_radius=20
)

edu.pack(
    fill="x",
    padx=40,
    pady=15
)

ctk.CTkLabel(
    edu,
    text="Riwayat Pendidikan",
    text_color=ACCENT,
    font=("Segoe UI", 20, "bold")
).pack(
    anchor="w",
    padx=20,
    pady=(15, 10)
)

riwayat = [
    "SDN 01 Jakarta",
    "SMPN 05 Jakarta",
    "SMAN 08 Jakarta",
    "Universitas Nahdlatul Ulama Indonesia"
]

for item in riwayat:
    ctk.CTkLabel(
        edu,
        text=f"• {item}",
        font=("Segoe UI", 13),
        text_color=TEXT
    ).pack(
        anchor="w",
        padx=25,
        pady=4
    )

# ==========================
# SKILL
# ==========================
skill = ctk.CTkFrame(
    card,
    fg_color=CARD2,
    corner_radius=20
)

skill.pack(
    fill="x",
    padx=40,
    pady=15
)

ctk.CTkLabel(
    skill,
    text="Skills",
    text_color=ACCENT,
    font=("Segoe UI", 20, "bold")
).pack(
    anchor="w",
    padx=20,
    pady=(15, 10)
)

skills = {
    "Python": 0.90,
    "Laravel": 0.85,
    "MySQL": 0.80,
    "HTML/CSS": 0.95
}

for nama, nilai in skills.items():

    ctk.CTkLabel(
        skill,
        text=nama,
        font=("Segoe UI", 13),
        text_color=TEXT
    ).pack(anchor="w", padx=20)

    bar = ctk.CTkProgressBar(skill)

    bar.pack(
        fill="x",
        padx=20,
        pady=(0, 10)
    )

    bar.set(nilai)

# ==========================
# BUTTON
# ==========================
ctk.CTkButton(
    card,
    text="Keluar",
    width=200,
    height=45,
    corner_radius=15,
    fg_color=ACCENT,
    hover_color="#2563EB",
    font=("Segoe UI", 14, "bold"),
    command=app.destroy
).pack(pady=25)

app.mainloop()