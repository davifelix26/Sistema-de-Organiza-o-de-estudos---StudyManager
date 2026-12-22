from csv import DictReader
from app import (
    adicionar_tarefas,
    ver_tarefas,
    concluir_tarefas,
    remover_tarefas,
    ver_sessao,
    adicionar_sessao_estudos,

)
# Funções do Gerenciador de tarefas
sessoes_estudos = []
# Menu principal
while True:
    print(f"""{30*'='}\n{10*" "}STUDYMANAGER\n{30*"="}
1 - Gerenciar Tarefas
2 - Gerenciar Estudos
0 - Sair""")
    try:
        opcao = int(input("Escolha uma opção: ".strip()))
        if opcao == 1:
            # Menu Principal do Gerenciador de Tarefas
            while True:
                print(10 * "=", "TAREFAS", 10 * "=", end='\n\n')
                print("1 - Adicionar Tarefas")
                print("2 - Ver Tarefas")
                print("3 - Concluir Tarefas")
                print("4 - Remover Tarefas")
                print("0 - Voltar ao menu")
                try:
                    entrada = int(input("Escolha uma opção: ".strip()))
                    if entrada == 1:
                        disciplina = input("Informe o nome da materia: ").strip()
                        conteudo = input("Informe o qual o tema da sua tarefa ou trabalho: ").strip().capitalize()
                        prazo = input("Informe a data em que a tarefa será entregue: ").strip()
                        print("Prioridade:\n1 - Alta\n2 - Media\n3 - Baixa\n")
                        prioridade = int(input("Escolha uma das opções: "))
                        while True:
                            if prioridade == 1:
                                prioridade = 'Alta'
                                break
                            elif prioridade == 2:
                                prioridade = 'Media'
                                break
                            elif prioridade == 3:
                                prioridade = 'Baixa'
                                break
                            else:
                                print("Prioridade:\n1 - Alta\n2 - Media\n3 - Baixa\n")
                                print("Por favor, informe apenas as opções acima.")
                                prioridade = int(input("Escolha uma das opções: "))
                        print("1 - Prova\n2 - Trabalho\n3 - Lição de casa")
                        tipo = int(input("Informe uma dessas opções: "))
                        while True:
                            if tipo == 1:
                                tipo = 'Prova'
                                break
                            elif tipo == 2:
                                tipo = 'Trabalho'
                                break
                            elif tipo == 3:
                                tipo = 'Lição de casa'
                                break
                            else:
                                print("Opção inválida. Tente novamente.")
                                print("1 - Prova\n2 - Trabalho\n3 - Lição de casa")
                                tipo = int(input("Informe uma dessas opções: "))
                        adicionar_tarefas(disciplina, conteudo, prazo, prioridade, tipo)
                    elif entrada == 2:
                        ver_tarefas()
                    elif entrada == 3:
                        ver_tarefas()
                        with open('tarefas.csv', 'r', encoding='utf-8', newline='') as file:
                            leitor = DictReader(file)
                            lista_tarefas = [elemento for elemento in leitor]
                            if not lista_tarefas:
                                print("A Sua lista de tarefas está vazia.")
                            else:
                                try:
                                    concluir = int(input("Informe o número da lista que você deseja concluir: "))
                                    concluir_tarefas(concluir)
                                except ValueError:
                                    print("HOUVE UM ERRO, TENTE NOVAMENTE.")
                    elif entrada == 4:
                        with open("tarefas.csv", "r", encoding='utf-8', newline='') as arquivo:
                            leitor = DictReader(arquivo)
                            lista = [elementos for elementos in leitor]
                            if not lista:
                                print("Sua lista de tarefas está vazia.")
                            else:
                                ver_tarefas()
                                try:
                                    remove = int(input("Informe o número da tarefa que você deseja remover: ").strip())
                                    print(remover_tarefas(remove))
                                except ValueError:
                                    print("HOUVE UM ERRO. POR FAVOR TENTE NOVAMENTE.")
                    elif entrada == 0:
                        print("Voltando ao menu principal...")
                        break
                    else:
                        print("Informe apenas uma das opções acima.".upper())
                except ValueError:
                    print("Valor inválido, por favor tente novamente")
                except KeyboardInterrupt:
                    break
        elif opcao == 2:
            # Menu Principal do Gerenciador de Estudos
            while True:
                print(10 * "=", "ESTUDOS", 10 * "=", end='\n\n')
                print("1 - Adicionar Sessão de Estudos.")
                print("2 - Ver Sessões de Estudos.")
                print("0 - Voltar ao menu")
                try:
                    entrada2 = int(input("Escolha uma das opções: ".strip()))

                    if entrada2 == 1:
                        materia_sessao = input("Informe a matéria de sessão: ").strip().capitalize()
                        conteudo = input("Informe o conteúdo da matéria: ").strip().capitalize()
                        data = input("Informe a data para você ir estudar: ").strip()
                        horario_inicio = input("Informe um horário inicial em que irá estudar: ").strip()
                        horario_fim = input("Informe um horário final em irá parar de estudar:  ").strip()
                        finalidade = input("Informe seu objetivo com essa sessão: ").capitalize().strip()
                        adicionar_sessao_estudos(materia_sessao, conteudo, data, horario_inicio, horario_fim, finalidade)
                    elif entrada2 == 2:
                        ver_sessao()
                    elif entrada2 == 0:
                        print("Voltando ao menu principal...")
                        break
                    else:
                        print("Informe apenas uma das opções acima.".upper())
                except ValueError:
                    print("Escolha inválida, por favor tente novamente.")
                except KeyboardInterrupt:
                    break
        elif opcao == 0:
            print("Saindo do sistema...")
            break
        else:
            print("Informe apenas uma das opções acima.".upper())
    except ValueError:
        print("Você informou um valor inválido. Tente Novamente.".upper())
    except KeyboardInterrupt:
        break