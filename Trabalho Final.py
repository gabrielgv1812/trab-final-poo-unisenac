class Equipamento:
   def __init__ (self, nome, qtd, valor_unitario ):
        self.nome = nome
        self.qtd = qtd
        self.valor_unitario = valor_unitario (float)

   def listarTudo(self):
    for arg in dir(self):
      if not arg.startswith('')and not callable(getattr(self, arg==arg)):
          valor = getattr(self,arg)
          print("{}: {}".format(arg, valor))

    def listarEspecifico (self, atributo):
       valor = getattr(self, atributo)
       print("{}: {}".format(atributo, valor))

    def updateAtributo(self, atributo):
        valor = input("Digite um novo valor para {}: ".format(atributo))
        setattr(self, atributo, valor)

    def valorTotal(self, atributo):
       return self.valor_unitario

    def emprestar(self, qtd):
       self.quantidade -= qtd
       print("Empréstimo de {} '{}' registrado.".format(qtd, self.nome))

    def devolver(self, qtd):
       self.quantidade += qtd
       print("Devolução de {} '{}' registrada.".format(qtd, self.nome))


       
    

class Inventario:
    def __init__ (self):
        self.inventario = []

    def cadastrar(self, nome, qtd, valor_unitario):
        novo = Equipamento(nome, qtd, valor_unitario)
        self.equipamentos.append(novo)
        print(f"'{nome}' cadastrado com sucesso!")

    def buscar(self,nome):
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


    
       
    
    



