class Veiculo:
    def __init__(self,cor,placa,numero_rodas):
        self.cor = cor
        self.placa = placa
        self.numero_rodas = numero_rodas

    def ligar_motor(self):
        print("O motor foi ligado")

    def __str__(self):
        return f"{self.__class__.__name__}:{', '.join(f'{key}={value}' for key, value in self.__dict__.items())}"

class Motocicleta(Veiculo):
    pass

class Carro(Veiculo):
    pass

class Caminhao(Veiculo):
    def __init__(self,cor,placa,numero_rodas,carregado):   
        super().__init__(cor,placa,numero_rodas)
        self.carregado = carregado

    def esta_carregado(self):
        print(f"{'Sim' if self.carregado else 'Não'} está carregado")

moto = Motocicleta("azul","XYZ-5678",2)
carro = Carro("preto","DEF-9012",4)
caminhao1 = Caminhao("vermelho","ABC-1234",6,True)
caminhao1.ligar_motor()
caminhao1.esta_carregado()
print(caminhao1)
print(carro)
print(moto)