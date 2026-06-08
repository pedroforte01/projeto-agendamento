# Sistema de Agendamento Desktop

Um aplicativo desktop desenvolvido em Python para gerenciamento de horários e agendamentos. O sistema conta com autenticação de usuários, persistência de dados em nuvem (PostgreSQL) e uma interface gráfica responsiva.

## 🛠 Tecnologias Utilizadas

* **Linguagem:** Python 3
* **Interface Gráfica:** CustomTkinter
* **Banco de Dados:** PostgreSQL (Hospedado via Neon)
* **Comunicação com DB:** `psycopg2`
* **Gerenciamento de Ambiente:** `python-dotenv`

## ⚙️ Funcionalidades

* **Sistema de Login:** Autenticação de usuários cadastrados no banco de dados com suporte a tecla `Enter` para submissão fluida.
* **Dashboard Responsivo:** Tela principal com redimensionamento dinâmico utilizando frames (escala automática sem travamentos).
* **Agendamento:** Seleção de dias da semana e horários disponíveis.
* **Visualização:** Lista em tempo real dos agendamentos atrelados ao usuário logado (via `CTkScrollableFrame`).

## 🚀 Como Executar o Projeto

### 1. Pré-requisitos
Certifique-se de ter o Python instalado em sua máquina. É recomendado o uso de um ambiente virtual (venv).

Instale as dependências necessárias executando:
```bash
pip install customtkinter psycopg2-binary python-dotenv
