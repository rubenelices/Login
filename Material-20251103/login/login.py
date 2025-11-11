# login.py
from tkinter import *
from tkinter import messagebox
from PIL import ImageTk, Image
from datetime import datetime
from login_db import LoginDB

class Login:
    def __init__(self, window_login):
        self.window = window_login
        self.db = LoginDB()  # conexión a la base de datos SQLite

        # Configuración de la ventana principal
        self.window.title("Ventana de acceso")
        self.window.geometry("45x0x450")
        self.window.resizable(0, 0)

        # Encabezado
        frame_enc = Frame(window_login)
        frame_enc.pack()

        img_login = Image.open("img/login.png")
        img_render = ImageTk.PhotoImage(img_login.resize((30, 30)))
        label_img = Label(frame_enc, image=img_render)
        label_img.image = img_render
        label_img.grid(row=0, column=0, sticky='s', padx=10, pady=30)

        Label(frame_enc, text="INICIAR SESIÓN", fg="black",
              font=("Comic Sans", 15), pady=10).grid(row=0, column=1)

        # Formulario de login
        frame_form = LabelFrame(window_login, text="Datos", font=("Comic Sans", 11))
        frame_form.pack()

        Label(frame_form, text="Usuario:", font=("Comic Sans", 13)).grid(row=0, column=0, padx=10, pady=(30, 15))
        self.user = Entry(frame_form, width=25, font=("Comic Sans", 13))
        self.user.focus()
        self.user.grid(row=0, column=1, padx=10, pady=(30, 15))

        Label(frame_form, text="Contraseña:", font=("Comic Sans", 13)).grid(row=1, column=0, padx=10, pady=(15, 30))
        self.passw = Entry(frame_form, width=25, font=("Comic Sans", 13), show="*")
        self.passw.grid(row=1, column=1, padx=10, pady=(15, 30))

        # Botones
        frame_btn = Frame(window_login)
        frame_btn.pack()

        Button(frame_btn, text="Acceder", command=self.login_user,
               height=2, width=12, bg="black", fg="#ffffff",
               font=("Comic Sans", 13)).grid(row=0, column=0, padx=10, pady=15)

        Button(frame_btn, text="Registrarse", command=self.open_register_window,
               height=2, width=12, bg="#444", fg="#ffffff",
               font=("Comic Sans", 13)).grid(row=0, column=1, padx=10, pady=15)


    def login_user(self):
        user = self.user.get().strip()
        password = self.passw.get().strip()

        if not user or not password:
            messagebox.showwarning("Campos vacíos", "Por favor completa todos los campos.")
            return

        if self.db.is_blocked(user):
            messagebox.showerror("Acceso denegado", "Tu usuario está bloqueado.")
            return

        if self.db.validate_user(user, password):
            messagebox.showinfo("Bienvenido", f"Has iniciado sesión como {user}")
            self.open_main_window(user)
        else:
            messagebox.showerror("Error", "Usuario o contraseña incorrectos.")

    def open_register_window(self):
        register_window = Toplevel(self.window)
        register_window.title("Registro de nuevo usuario")
        register_window.geometry("420x380")
        register_window.resizable(0, 0)

        frame_reg = LabelFrame(register_window, text="Registrar usuario", font=("Comic Sans", 11))
        frame_reg.pack(pady=20)

        Label(frame_reg, text="Nuevo usuario:", font=("Comic Sans", 13)).grid(row=0, column=0, padx=10, pady=15)
        new_user = Entry(frame_reg, width=25, font=("Comic Sans", 13))
        new_user.grid(row=0, column=1, padx=10, pady=15)

        Label(frame_reg, text="Nueva contraseña:", font=("Comic Sans", 13)).grid(row=1, column=0, padx=10, pady=15)
        new_pass = Entry(frame_reg, width=25, font=("Comic Sans", 13), show="*")
        new_pass.grid(row=1, column=1, padx=10, pady=15)

        Label(frame_reg, text="Fecha de nacimiento (YYYY-MM-DD):", font=("Comic Sans", 13)).grid(row=2, column=0, padx=10, pady=15)
        new_birth = Entry(frame_reg, width=25, font=("Comic Sans", 13))
        new_birth.grid(row=2, column=1, padx=10, pady=15)

        # --- función interna de registro ---
        def register_user():
            username = new_user.get().strip()
            password = new_pass.get().strip()
            birthday = new_birth.get().strip()

            if not username or not password or not birthday:
                messagebox.showwarning("Campos vacíos", "Por favor completa todos los campos.")
                return

            # Verificar formato y edad
            try:
                birth_date = datetime.strptime(birthday, "%Y-%m-%d")
                today = datetime.now()
                age = (today - birth_date).days // 365

                if age < 18:
                    messagebox.showerror("Acceso denegado", "Debes ser mayor de 18 años para registrarte.")
                    return

            except ValueError:
                messagebox.showerror("Formato incorrecto", "La fecha debe tener el formato YYYY-MM-DD (por ejemplo, 2004-11-03).")
                return

            # Insertar en la base de datos
            if self.db.add_user(username, password, birthday):
                messagebox.showinfo("Registro exitoso", f"El usuario '{username}' ha sido creado correctamente.")
                register_window.destroy()
            else:
                messagebox.showerror("Error", "El usuario ya existe.")

        Button(register_window, text="Registrar", command=register_user,
               height=2, width=12, bg="green", fg="white",
               font=("Comic Sans", 13)).pack(pady=20)


    def open_main_window(self, username):
        self.window.destroy()
        new_window = Tk()
        new_window.title("Acceso al programa")
        new_window.geometry("600x500")

        frame_enc = Frame(new_window)
        frame_enc.pack()

        img_user = Image.open("img/user.png")
        img_render = ImageTk.PhotoImage(img_user.resize((50, 50)))
        label_img = Label(frame_enc, image=img_render)
        label_img.image = img_render
        label_img.grid(row=0, column=0, sticky='s', padx=20, pady=50)

        Label(frame_enc, text=f"Bienvenido, {username}",
              fg="black", font=("Comic Sans", 25), pady=50).grid(row=0, column=1)

        new_window.mainloop()



if __name__ == '__main__':
    window_login = Tk()
    application = Login(window_login)
    window_login.mainloop()
