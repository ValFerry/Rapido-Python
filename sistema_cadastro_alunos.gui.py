import csv
import os
import tkinter as tk
from tkinter import ttk
from tkinter import messagebox

ARQUIVO_CSV = "alunos.csv"

# --- Funções de arquivo e CRUD ---

def criar_arquivo():
    if not os.path.exists(ARQUIVO_CSV):
        with open(ARQUIVO_CSV, mode='w', newline='') as file:
            writer = csv.writer(file)
            writer.writerow(["ID", "Nome", "Idade", "Curso"])

def gerar_id():
    try:
        with open(ARQUIVO_CSV, mode='r', newline='') as file:
            reader = csv.reader(file)
            next(reader)
            ids = [int(linha[0]) for linha in reader]
            return max(ids)+1 if ids else 1
    except Exception:
        return 1

def cadastrar_aluno(nome, idade, curso):
    if not nome or not idade or not curso:
        messagebox.showerror("Erro", "Todos os campos são obrigatórios!")
        return
    try:
        idade = int(idade)
    except ValueError:
        messagebox.showerror("Erro", "Idade deve ser um número!")
        return

    aluno_id = gerar_id()
    try:
        with open(ARQUIVO_CSV, mode='a', newline='') as file:
            writer = csv.writer(file)
            writer.writerow([aluno_id, nome, idade, curso])
        messagebox.showinfo("Sucesso", f"Aluno {nome} cadastrado com sucesso!")
        atualizar_lista()
    except Exception as e:
        messagebox.showerror("Erro", f"Erro ao cadastrar aluno: {e}")

def listar_alunos():
    alunos = []
    try:
        with open(ARQUIVO_CSV, mode='r', newline='') as file:
            reader = csv.reader(file)
            next(reader)
            alunos = list(reader)
    except Exception as e:
        messagebox.showerror("Erro", f"Erro ao listar alunos: {e}")
    return alunos

def atualizar_lista():
    for item in tree.get_children():
        tree.delete(item)
    for aluno in listar_alunos():
        tree.insert("", tk.END, values=aluno)

def editar_aluno(aluno_id, nome, idade, curso):
    if not nome or not idade or not curso:
        messagebox.showerror("Erro", "Todos os campos são obrigatórios!")
        return
    try:
        idade = int(idade)
    except ValueError:
        messagebox.showerror("Erro", "Idade deve ser um número!")
        return

    try:
        with open(ARQUIVO_CSV, mode='r', newline='') as file:
            reader = csv.reader(file)
            linhas = list(reader)

        for i, linha in enumerate(linhas):
            if i == 0:
                continue
            if int(linha[0]) == int(aluno_id):
                linhas[i] = [aluno_id, nome, idade, curso]
                break

        with open(ARQUIVO_CSV, mode='w', newline='') as file:
            writer = csv.writer(file)
            writer.writerows(linhas)
        messagebox.showinfo("Sucesso", "Aluno atualizado com sucesso!")
        atualizar_lista()
    except Exception as e:
        messagebox.showerror("Erro", f"Erro ao editar aluno: {e}")

def deletar_aluno(aluno_id):
    try:
        with open(ARQUIVO_CSV, mode='r', newline='') as file:
            reader = csv.reader(file)
            linhas = list(reader)

        novo_arquivo = [linhas[0]]
        deletado = False
        for linha in linhas[1:]:
            if int(linha[0]) != int(aluno_id):
                novo_arquivo.append(linha)
            else:
                deletado = True

        if not deletado:
            messagebox.showerror("Erro", "Aluno não encontrado.")
            return

        with open(ARQUIVO_CSV, mode='w', newline='') as file:
            writer = csv.writer(file)
            writer.writerows(novo_arquivo)
        messagebox.showinfo("Sucesso", "Aluno deletado com sucesso!")
        atualizar_lista()
    except Exception as e:
        messagebox.showerror("Erro", f"Erro ao deletar aluno: {e}")

# --- Funções da interface gráfica ---

def cadastrar_click():
    cadastrar_aluno(entry_nome.get(), entry_idade.get(), entry_curso.get())
    entry_nome.delete(0, tk.END)
    entry_idade.delete(0, tk.END)
    entry_curso.delete(0, tk.END)

def selecionar_aluno(event):
    selected = tree.focus()
    if selected:
        values = tree.item(selected, "values")
        entry_nome.delete(0, tk.END)
        entry_nome.insert(0, values[1])
        entry_idade.delete(0, tk.END)
        entry_idade.insert(0, values[2])
        entry_curso.delete(0, tk.END)
        entry_curso.insert(0, values[3])

def editar_click():
    selected = tree.focus()
    if selected:
        values = tree.item(selected, "values")
        editar_aluno(values[0], entry_nome.get(), entry_idade.get(), entry_curso.get())

def deletar_click():
    selected = tree.focus()
    if selected:
        values = tree.item(selected, "values")
        deletar_aluno(values[0])

# --- Inicialização da interface ---

criar_arquivo()

root = tk.Tk()
root.title("Sistema de Cadastro de Alunos")
root.geometry("800x500")  # Aumenta o tamanho da janela
root.resizable(True, True)  # Permite redimensionar

# Frame de entrada de dados
frame_entrada = tk.Frame(root)
frame_entrada.pack(pady=10)

# Linha 1: Nome e Idade
tk.Label(frame_entrada, text="Nome:").grid(row=0, column=0, padx=5, pady=5, sticky="e")
entry_nome = tk.Entry(frame_entrada, width=30)
entry_nome.grid(row=0, column=1, padx=5, pady=5)

tk.Label(frame_entrada, text="Idade:").grid(row=0, column=2, padx=5, pady=5, sticky="e")
entry_idade = tk.Entry(frame_entrada, width=10)
entry_idade.grid(row=0, column=3, padx=5, pady=5)

# Linha 2: Curso e Botões
tk.Label(frame_entrada, text="Curso:").grid(row=1, column=0, padx=5, pady=5, sticky="e")
entry_curso = tk.Entry(frame_entrada, width=30)
entry_curso.grid(row=1, column=1, padx=5, pady=5)

btn_cadastrar = tk.Button(frame_entrada, text="Cadastrar", width=12, command=cadastrar_click)
btn_cadastrar.grid(row=1, column=2, padx=5, pady=5)

btn_editar = tk.Button(frame_entrada, text="Editar", width=12, command=editar_click)
btn_editar.grid(row=1, column=3, padx=5, pady=5)

btn_deletar = tk.Button(frame_entrada, text="Deletar", width=12, command=deletar_click)
btn_deletar.grid(row=1, column=4, padx=5, pady=5)

# Frame da lista de alunos
frame_lista = tk.Frame(root)
frame_lista.pack(pady=10, fill=tk.BOTH, expand=True)

# Scrollbar vertical
scrollbar_y = tk.Scrollbar(frame_lista, orient="vertical")
scrollbar_y.pack(side=tk.RIGHT, fill=tk.Y)

tree = ttk.Treeview(
    frame_lista,
    columns=("ID", "Nome", "Idade", "Curso"),
    show="headings",
    yscrollcommand=scrollbar_y.set
)
tree.heading("ID", text="ID")
tree.heading("Nome", text="Nome")
tree.heading("Idade", text="Idade")
tree.heading("Curso", text="Curso")

tree.column("ID", width=50)
tree.column("Nome", width=200)
tree.column("Idade", width=50)
tree.column("Curso", width=200)

tree.pack(fill=tk.BOTH, expand=True)
scrollbar_y.config(command=tree.yview)

tree.bind("<<TreeviewSelect>>", selecionar_aluno)

atualizar_lista()

root.mainloop()
