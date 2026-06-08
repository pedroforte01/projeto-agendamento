import customtkinter as ctk
from backend import dashboard
from backend.banco import verificar_acesso

myApp = ctk.CTk()
myApp.geometry("800x600")
myApp.title("My App")


label_msg = ctk.CTkLabel(myApp, text="", text_color="red")
label_msg.pack(pady=10)

def abrir_tela_agendamento(usuario):
    dashboard.abrir_tela_agendamento(usuario)


def login():
    ctk.CTkLabel(myApp, text="Login").pack(pady=20)
    usuario_entry = ctk.CTkEntry(myApp, placeholder_text="Usuário")
    usuario_entry.pack(pady=10)
    senha_entry = ctk.CTkEntry(myApp, show="*", placeholder_text="Senha")
    senha_entry.pack(pady=10)

    def tentar_login(event=None):
        usuario = usuario_entry.get()
        senha = senha_entry.get()

        if verificar_acesso(usuario, senha):
            print("Login bem-sucedido!")
            myApp.destroy()
            abrir_tela_agendamento(usuario)

        else:
            print("Erro no Login.")
            label_msg.configure(text="Usuário ou senha incorretos.")
            senha_entry.delete(0, 'end')
            senha_entry.focus()

    ctk.CTkButton(myApp, text="Entrar", command=tentar_login).pack(pady=20)
    myApp.bind('<Return>', tentar_login)
    myApp.mainloop()

    
login()