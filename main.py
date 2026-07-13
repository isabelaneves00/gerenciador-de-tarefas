import json
import os

ARQUIVO = "tarefas.json"


def carregar():
    if os.path.exists(ARQUIVO):
        with open(ARQUIVO, "r", encoding="utf-8") as f:
            return json.load(f)
    return []


def salvar(tarefas):
    with open(ARQUIVO, "w", encoding="utf-8") as f:
        json.dump(tarefas, f, indent=4, ensure_ascii=False)


def listar(tarefas):
    if not tarefas:
        print("\nNenhuma tarefa cadastrada.\n")
        return

    print()

    for i, tarefa in enumerate(tarefas, start=1):
        status = "✔" if tarefa["concluida"] else "✘"
        print(f"{i}. {tarefa['titulo']} [{status}]")

    print()


def adicionar(tarefas):
    titulo = input("Título: ")

    tarefas.append({
        "titulo": titulo,
        "concluida": False
    })

    salvar(tarefas)


def concluir(tarefas):
    listar(tarefas)

    if tarefas:
        indice = int(input("Número da tarefa: ")) - 1

        if 0 <= indice < len(tarefas):
            tarefas[indice]["concluida"] = True
            salvar(tarefas)


tarefas = carregar()

while True:

    print("""
1 - Adicionar
2 - Listar
3 - Concluir
0 - Sair
""")

    op = input("Escolha: ")

    if op == "1":
        adicionar(tarefas)

    elif op == "2":
        listar(tarefas)

    elif op == "3":
        concluir(tarefas)

    elif op == "0":
        break