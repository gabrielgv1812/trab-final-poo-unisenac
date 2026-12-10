class Equipamento:
    def __init__(self, nome, quantidade, valor_unitario):
        self.nome = nome
        self.quantidade = quantidade
        self.valor_unitario = valor_unitario

    def listarTudo(self):
        for arg in dir(self):
            if not arg.startswith('__') and not callable(getattr(self, arg)):
                valor = getattr(self, arg)
                print("{}: {}".format(arg, valor))

    def listarEspecifico(self, atributo):
        valor = getattr(self, atributo)
        print("{}: {}".format(atributo, valor))

    def updateAtributo(self, atributo):
        valor = input("Digite um novo valor para {}: ".format(atributo))
        setattr(self, atributo, valor)

    def valorTotal(self):
        return self.valor_unitario

    def emprestar(self, qtd):
        self.quantidade -= qtd
        print("Empréstimo de {} '{}' registrado.".format(qtd, self.nome))

    def devolver(self, qtd):
        self.quantidade += qtd
        print("Devolução de {} '{}' registrada.".format(qtd, self.nome))


class Inventario:
    def __init__(self):
        self.equipamentos = []

    def cadastrar(self, nome, quantidade, valor_unitario):
        novo = Equipamento(nome, quantidade, valor_unitario)
        self.equipamentos.append(novo)
        print("'{}' cadastrado com sucesso!".format(nome))

    def buscar(self, nome):
        for eq in self.equipamentos:
            if eq.nome == nome:
                return eq
        return None

    def listar(self):
        print("\n{:<15}{:>5}{:>15}{:>15}".format(
            "Equipamento", "Qtd", "Valor Unit.", "Valor Total"))
        print("-" * 50)

        total_unidades = 0
        total_valor = 0.0

        for eq in self.equipamentos:
            total_item = eq.valor_unitario
            print("{:<15}{:>5}R$ {:>12.2f}R$ {:>12.2f}".format(
                eq.nome, eq.quantidade, eq.valor_unitario, total_item))
            total_unidades += eq.quantidade
            total_valor += total_item

        print("-" * 50)
        print("Total de unidades: {}".format(total_unidades))
        print("Valor total do inventário: R$ {:.2f}".format(total_valor))


# Programa principal

if __name__ == "__main__":
    inv = Inventario()
    inv.cadastrar("Notebook", 8, 3200.00)
    inv.cadastrar("Multimetro", 15, 180.00)

    while True:
        print("\n===== LabMaker UniSenac =====")
        print("1 - Cadastrar Equipamentos")
        print("2 - Listar Inventário")
        print("3 - Registrar Empréstimo")
        print("4 - Registrar Devolução")
        print("5 - Excluir Equipamento")
        print("0 - Sair")

        # ⚠️ Equívoco 8: sem try/except e sem validar se é dígito
        opcao = input("Escolha uma opção: ")

        if opcao == '1':
            while True:
                nome = input("Nome do equipamento (ou 'FIM' para encerrar): ").strip()
                if nome.upper() == 'FIM':
                    break
                # ⚠️ Equívoco 9: sem try/except — se digitar letra, quebra
                qtd = int(input("Quantidade inicial: "))
                valor = float(input("Valor unitário: R$ "))
                inv.cadastrar(nome, qtd, valor)

        elif opcao == '2':
            inv.listar()

        elif opcao == '3':
            nome = input("Equipamento a emprestar: ")
            eq = inv.buscar(nome)
            if eq is None:
                print("Equipamento não encontrado!")
            else:
                qtd = int(input("Quantidade: "))
                eq.emprestar(qtd)

        elif opcao == '4':
            nome = input("Equipamento devolvido: ")
            eq = inv.buscar(nome)
            if eq is None:
                print("Equipamento não encontrado!")
            else:
                qtd = int(input("Quantidade: "))
                eq.devolver(qtd)

        elif opcao == '5':
            print("[Exclusão — ainda não implementado]")

        elif opcao == '0':
            print("Encerrando... Até logo!")
            break
        else:
            print("Opção inválida!")