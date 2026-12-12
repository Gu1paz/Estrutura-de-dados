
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
        self.proxima_senha = 1
        self.atendidos = 0

    def esta_vazia(self):
        return self.inicio is None


    def enfileirar(self, nome, servico):
        novo = Atendimento(self.proxima_senha, nome, servico)
        self.proxima_senha = self.proxima_senha + 1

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
    fila = Fila()

    while True:
        print("\n=== " + nome_local + " - FILA DE ATENDIMENTO ===")
        print("1 - Registrar chegada")
        print("2 - Chamar próximo")
        print("3 - Ver próximo (sem remover)")
        print("4 - Listar fila")
        print("5 - Resumo do dia")
        print("0 - Sair")
        opcao = input("Escolha: ")

        if opcao == "1":
            nome = input("Nome do cliente: ")
            servico = input("Serviço desejado: ")
            if nome == "" or servico == "":
                print("Nome e serviço não podem ser vazios.")
            else:
                cliente = fila.enfileirar(nome, servico)
                print("Entrou na fila: Senha", cliente.senha, "-", cliente.nome)

        elif opcao == "2":
            cliente = fila.desenfileirar()
            if cliente is None:
                print("Fila vazia.")
            else:
                print("Atendendo: Senha", cliente.senha, "-", cliente.nome, "-", cliente.servico)

        elif opcao == "3":
            cliente = fila.proximo()
            if cliente is None:
                print("Fila vazia.")
            else:
                print("Próximo: Senha", cliente.senha, "-", cliente.nome, "-", cliente.servico)

        elif opcao == "4":
            if fila.esta_vazia():
                print("Fila vazia.")
            else:
                print(fila.tamanho, "na fila:")
                fila.listar()

        elif opcao == "5":
            print("Aguardando:", fila.tamanho)
            print("Já atendidos:", fila.atendidos)

        elif opcao == "0":
            print("Encerrando.")
            break

        else:
            print("Opção inválida.")

        input("\nPressione Enter para voltar ao menu...")


menu()