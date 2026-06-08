import customtkinter as ctk
import backend.banco 

def abrir_tela_agendamento(usuario):
    janela_dash = ctk.CTk()
    janela_dash.geometry("800x600")
    janela_dash.title(f'Dashboard - Usuário: {usuario}')

    janela_dash.grid_columnconfigure(0, weight=1)
    janela_dash.grid_columnconfigure(1, weight=2)
    janela_dash.grid_rowconfigure(0, weight=1)

    # Formulário
    frame_form = ctk.CTkFrame(janela_dash)
    frame_form.grid(row=0, column=0, padx=20, pady=20, sticky="nsew")

    combo_dia = ctk.CTkComboBox(frame_form, values=["Segunda", "Terça", "Quarta", "Quinta", "Sexta"], state="readonly")
    combo_dia.pack(pady=10)
    combo_hora = ctk.CTkComboBox(frame_form, values=["08:00", "09:00", "10:00", "11:00", "12:00"], state="readonly")
    combo_hora.pack(pady=10)

    # Lista
    frame_lista = ctk.CTkScrollableFrame(janela_dash, label_text="Meus Agendamentos")
    frame_lista.grid(row=0, column=1, padx=20, pady=20, sticky="nsew")

    # Função para atualizar a tela
    def carregar_lista():
        for widget in frame_lista.winfo_children():
            widget.destroy()
        agendamentos = backend.banco.buscar_agendamentos(usuario) # Certifique-se de passar o usuário
        for dia, hora in agendamentos:
            ctk.CTkLabel(frame_lista, text=f"{usuario}: {dia} às {hora}").pack(anchor="w")

    # Função do botão
    def salvar_no_banco():
        backend.banco.inserir_agendamento(usuario, combo_dia.get(), combo_hora.get())
        carregar_lista() # Atualiza a lista automaticamente após salvar

    btn_agendar = ctk.CTkButton(frame_form, text="Agendar", command=salvar_no_banco, fg_color="green")
    btn_agendar.pack(pady=20)

    # Carrega a lista pela primeira vez ao abrir
    carregar_lista()
    
    janela_dash.mainloop()