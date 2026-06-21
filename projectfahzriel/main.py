import customtkinter as ctk
from database import init_database, insert_default_data
from views.view_login import LoginView
from views.view_mahasiswa_dashboard import MahasiswaDashboard
from views.view_dosen_dashboard import DosenDashboard

# Theme
ctk.set_appearance_mode("light")
ctk.set_default_color_theme("blue")


class AbsensiApp:

    def __init__(self):

        self.root = ctk.CTk()

        self.root.title("Sistem Absensi Mahasiswa")

        # Fullscreen
        self.root.state("zoomed")

        # Resize aktif
        self.root.resizable(True, True)

        # Database
        init_database()
        insert_default_data()

        # Login pertama
        self.show_login()

    def show_login(self):

        self.clear_window()
        LoginView(
            self.root,
            self.on_login_success
        )

    def on_login_success(self, user):

        self.clear_window()

        if user["role"] == "mahasiswa":

            MahasiswaDashboard(
                self.root,
                user,
                self.show_login
            )

        elif user["role"] == "dosen":

            DosenDashboard(
                self.root,
                user,
                self.show_login
            )

    def clear_window(self):

        for widget in self.root.winfo_children():
            widget.destroy()

    def run(self):

        self.root.mainloop()


if __name__ == "__main__":

    app = AbsensiApp()
    app.run()