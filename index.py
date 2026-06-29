import json
import os

if os.path.exists("dados.json"):
    with open("dados.json", "r", encoding="utf-8") as f:
        tarefas = json.load(f)
else :
    tarefas = {"lista" : []}

print("O que você quer fazer agora?")

while True :
    user_input = input("Escolha n para nova tarefa, v para ver a lista, c para sair ou r para remover alguma das tarefas:")

    if user_input == "n":
        tarefa = input("Qual é a nova tarefa?")
        feito = input("Essa nova tarefa está feita? (Sim ou Não)").lower()

        if feito not in ("sim", "não"):
            print("comando inválido")
            continue
        
        nova_tarefa = {
            "texto" : tarefa,
            "feita" : feito
        }

        tarefas["lista"].append(nova_tarefa)
        print("Nova tarefa adicionada")
    
    elif user_input == "v":
        for i, tarefa in enumerate(tarefas["lista"], start=1):
            print(f"{i}. {tarefa['texto']} | Feita: {tarefa['feita']}")
    
    elif user_input == "c":
        print("Saída completa")
        break

    elif user_input =="r":
        for i, tarefa in enumerate(tarefas["lista"], start=1):
            print(f"{i}. {tarefa['texto']} | Feita: {tarefa['feita']}");
        numero = int(input("Qual tarefa deseja remover?:"))
        if numero < 1 or numero > len(tarefas["lista"]):
            print("Número Inválido")
        else:
            tarefas["lista"].pop(numero - 1)

    else:
        print("Opção Inválida")

with open("dados.json", "w", encoding="utf=8") as f:
    json.dump(tarefas, f, indent=2, ensure_ascii=False)