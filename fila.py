class Atendimento:
    def __init__(self, senha, nome, servico):
        self.senha = senha
        self.nome = nome
        self.servico = servico
        self.proximo = None


class Fila:
    def __init__(self):
        self.inicio = None  
        self.fim = None     
        self.tamanho = 0
        self.atendidos = 0

    def esta_vazia(self):
        return self.inicio is None

    
    def enfileirar(self, senha, nome, servico):
        novo = Atendimento(senha, nome, servico)

        if self.esta_vazia():
            self.inicio = novo
        else:
            self.fim.proximo = novo

        self.fim = novo
        self.tamanho = self.tamanho + 1
        return novo

    
    def desenfileirar(self):
        if self.esta_vazia():
            return None

        removido = self.inicio
        self.inicio = removido.proximo

        if self.inicio is None:  
            self.fim = None

        self.tamanho = self.tamanho - 1
        self.atendidos = self.atendidos + 1
        return removido


    def proximo(self):
        return self.inicio

    
    def listar(self):
        atual = self.inicio
        posicao = 1
        while atual is not None:
            print(posicao, "- Senha", atual.senha, "-", atual.nome, "-", atual.servico)
            posicao = posicao + 1
            atual = atual.proximo


def menu():
    nome_local = "Barbearia do Zé"
    fila_prioritaria = Fila()
    fila_normal = Fila()
    proxima_senha = 1

    while True:
        print("\n=== " + nome_local + " - FILA DE ATENDIMENTO ===")
        print("1 - Registrar chegada")
        print("2 - Chamar próximo")
        print("3 - Ver próximo (sem remover)")
        print("4 - Listar filas")
        print("5 - Resumo do dia")
        print("0 - Sair")
        opcao = input("Escolha: ")

        if opcao == "1":
            nome = input("Nome do cliente: ")
            servico = input("Serviço desejado: ")
            print("Prioritário = idoso, gestante, criança no colo ou PCDs (Pessoas com Deficiência).")
            prioritario = input("O cliente é prioritário? (sim/não): ")

            if nome == "" or servico == "":
                print("Nome e serviço não podem ser vazios.")
            elif prioritario != "sim" and prioritario != "não":
                print("Responda apenas sim ou não.")
            else:
                if prioritario == "sim":
                    cliente = fila_prioritaria.enfileirar(proxima_senha, nome, servico)
                    tipo = "prioritária"
                else:
                    cliente = fila_normal.enfileirar(proxima_senha, nome, servico)
                    tipo = "normal"
                proxima_senha = proxima_senha + 1
                print("Entrou na fila " + tipo + ": Senha", cliente.senha, "-", cliente.nome)

        elif opcao == "2":
            if fila_prioritaria.tamanho > 0:
                cliente = fila_prioritaria.desenfileirar()
                tipo = "prioritária"
            else:
                cliente = fila_normal.desenfileirar()
                tipo = "normal"

            if cliente is None:
                print("As duas filas estão vazias.")
            else:
                print("Atendendo (fila " + tipo + "): Senha", cliente.senha, "-", cliente.nome, "-", cliente.servico)

        elif opcao == "3":
            if fila_prioritaria.tamanho > 0:
                cliente = fila_prioritaria.proximo()
                tipo = "prioritária"
            else:
                cliente = fila_normal.proximo()
                tipo = "normal"

            if cliente is None:
                print("As duas filas estão vazias.")
            else:
                print("Próximo (fila " + tipo + "): Senha", cliente.senha, "-", cliente.nome, "-", cliente.servico)

        elif opcao == "4":
            print("Fila prioritária:", fila_prioritaria.tamanho)
            fila_prioritaria.listar()
            print("Fila normal:", fila_normal.tamanho)
            fila_normal.listar()

        elif opcao == "5":
            print("Aguardando - prioritária:", fila_prioritaria.tamanho, "| normal:", fila_normal.tamanho)
            print("Já atendidos - prioritária:", fila_prioritaria.atendidos, "| normal:", fila_normal.atendidos)

        elif opcao == "0":
            print("Encerrando.")
            break

        else:
            print("Opção inválida.")

        input("\nPressione Enter para voltar ao menu...")


menu()