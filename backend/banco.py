
import psycopg2
import os
from dotenv import load_dotenv

load_dotenv()
URL_CONEXAO = os.getenv("DATABASE_URL", "postgresql://postgres:postgres@localhost:5432/agendamento")


def verificar_acesso(usuario_digitado, senha_digitada):
    try:
        conn = psycopg2.connect(URL_CONEXAO)
        cursor = conn.cursor()
        cursor.execute(
            "SELECT id FROM usuarios WHERE usuario = %s AND senha = %s", 
            (usuario_digitado, senha_digitada)
        )
        acesso = cursor.fetchone()
        cursor.close()
        conn.close()
        return acesso is not None 
    except Exception as e:
        print(f"Erro de conexão: {e}")
        return False


def buscar_agendamentos(usuario_logado): 
    try:
        conn = psycopg2.connect(URL_CONEXAO)
        cursor = conn.cursor()
        # Filtre pelo usuário! Se você não filtrar, pode estar buscando agendamentos vazios ou de outros testes
        cursor.execute("SELECT dia_semana, horario FROM agendamentos WHERE usuario_nome = %s", (usuario_logado,))
        dados = cursor.fetchall()
        print(f"DEBUG: Busquei para '{usuario_logado}' e encontrei: {dados}")
        cursor.close()
        conn.close()
        return dados
    except Exception as e:
        print(f"ERRO NO SELECT: {e}")
        return []
    
def inserir_agendamento(usuario, dia, hora):
    try:
        conn = psycopg2.connect(URL_CONEXAO)
        cursor = conn.cursor()
        cursor.execute(
            "INSERT INTO agendamentos (usuario_nome, dia_semana, horario) VALUES (%s, %s, %s)",
            (usuario, dia, hora)
        )
        conn.commit()
        cursor.close()
        conn.close()
        print(f"Sucesso: Agendamento salvo para {usuario}")
        return True
    except Exception as e:
        print(f"ERRO AO SALVAR: {e}")
        return False 