from os.path import getsize
import csv

def adicionar_tarefas(materia, tema, data_entrega, atencao, tipo_tarefa):
    with open('tarefas.csv', mode='a', encoding='utf-8', newline='') as file:
        estrutura_tarefa = {
            "Disciplina":materia,
            "Conteudo":tema,
             "Prazo":data_entrega,
            "Prioridade":atencao,
            "Tipo":tipo_tarefa,
            "Status": 'Pendente'
        }
        escritor = csv.writer(file)
        if getsize('tarefas.csv') == 0:
            escritor.writerow(estrutura_tarefa.keys())
        escritor.writerow(estrutura_tarefa.values())
    print("Tarefa adicionada com sucesso!")
def ver_tarefas():
    try:
        with open('tarefas.csv', 'r', encoding='utf-8', newline='') as file:
            identificador_tarefas = 0
            leitor_csv = csv.DictReader(file)
            for elemento in leitor_csv:
                identificador_tarefas+=1
                print(f"[{identificador_tarefas}] {elemento['Disciplina']}")
                print(f"\tTipo: {elemento['Tipo']}")
                print(f"\tTema: {elemento['Conteudo']}")
                print(f"\tData: {elemento['Prazo']}")
                print(f"\tPrioridade: {elemento['Prioridade']}")
                print(f"\tStatus: {elemento['Status']}")
    except FileNotFoundError:
        print("O arquivo não foi encontrado. Você apagou o arquivo ou não deve ter nenhuma tarefa cadastrada. Tente novamente")
def concluir_tarefas(elemento):
    try:
        with open('tarefas.csv', 'r', encoding='utf-8', newline='') as file:
            leitor = csv.DictReader(file)
            lista_tarefas = [tarefas for tarefas in leitor]
            if 1 <= elemento <= len(lista_tarefas):
                if lista_tarefas[elemento-1]['Status'] == 'Concluído':
                    return "Esta tarefa já está concluída"
                else:
                    lista_tarefas[elemento-1]['Status'] = "Concluído"
            else:
                print("Esta tarefa não existe. Por favor tente novamente.")
    except FileNotFoundError:
        print("O arquivo não foi encontrado. Você apagou o arquivo ou não deve ter nenhuma tarefa cadastrada. Tente novamente")

    with open('tarefas.csv', 'w', encoding='utf-8', newline='') as arquivo:
        escritor = csv.DictWriter(arquivo, fieldnames=['Disciplina', 'Conteudo', 'Prazo', 'Prioridade', 'Tipo', 'Status'])
        escritor.writeheader()
        escritor.writerows(lista_tarefas)
        return "TAREFA CONCLUÍDA COM SUCESSO!"
def remover_tarefas(posicao):
    try:
        with open('tarefas.csv', 'r', encoding='utf-8', newline='') as file:
            leitor = csv.DictReader(file)
            lista_tarefas = [elementos for elementos in leitor]
            if 1 <= posicao <= len(lista_tarefas):
                lista_tarefas.pop(posicao-1)
                with open('tarefas.csv', 'w', encoding='utf-8', newline='') as arquivo:
                    leitor = csv.DictWriter(arquivo, fieldnames=['Disciplina', 'Conteudo', 'Prazo', 'Prioridade', 'Tipo', 'Status'])
                    leitor.writeheader()
                    leitor.writerows(lista_tarefas)
                return "TAREFA REMOVIDA COM SUCESSO!"
            else:
                return "O número da tarefa digitada não existe."
    except FileNotFoundError:
        print("O arquivo não foi encontrado. Você apagou o arquivo ou não deve ter nenhuma tarefa cadastrada. Tente novamente")

# Funções do Gerenciador de Estudos
def adicionar_sessao_estudos(nome_materia, tema, dia, horario_inicial, horario_final, objetivo):
    estrutura_sessao = {
        "Materia":nome_materia,
        "Conteudo":tema,
        "Data":dia,
        "Horario_inicial":horario_inicial,
        "Horario_final":horario_final,
        "Finalidade":objetivo,
        "Status":"Pendente"
    }
    with open('sessoes_estudos.csv', 'a', encoding='utf-8', newline='') as file:
        escritor = csv.writer(file)
        if getsize('sessoes_estudos.csv') == 0:
            escritor.writerow(estrutura_sessao.keys())
        escritor.writerow(estrutura_sessao.values())
def ver_sessao():
    """
[1]
18/09/2026 — 19:00 às 20:30
Matemática
Função quadrática
Objetivo: Resolver 15 exercícios.
    """
    try:
        with open("sessoes_estudos.csv", 'r', encoding='utf-8', newline='') as file:
            leitor = csv.DictReader(file)
            idenificador_sessao = 0
            for i in leitor:
                idenificador_sessao += 1
                print(f"""[{idenificador_sessao}]\nData e Horário: {i['Data']} - {i['Horario_inicial']} ás {i['Horario_final']}\nMateria: {i['Materia']}
Tema: {i['Conteudo']}
Objetivo: {i['Finalidade']}
Estado: {i['Status']}""")
    except FileNotFoundError:
        print("Arquivo não foi encontrado. Por favor tente criar uma nova sessão.")