class Veiculo:
    def __init__(self, marca, modelo, ano):
        self.marca = marca
        self.modelo = modelo
        self.ano = ano
    def ligarMotor(self):
        print(f"O motor do veículo está ligado.")

class Carro(Veiculo):
    def __init__(self, marca, modelo, ano):
        super().__init__(marca, modelo, ano)
    def ligarMotor(self):
         print(f"O motor do carro {self.modelo} está ligado.")

class Moto(Veiculo):
    def __init__(self, marca, modelo, ano, cilindradas):
        super().__init__(marca, modelo, ano)
        self.cilindradas = cilindradas
    def ligarMotor(self):
        print(f"O motor da moto {self.modelo} está ligado com {self.cilindradas} cilindradas.")

carro1 = Carro("Toyota", "Corolla", 2022)
carro2 = Carro("Honda", "Civic", 2021)

moto1 = Moto("Honda", "PCX", 2025, 160)

moto2 = Moto("Yamaha", "MT-07", 2023, 155)


veiculos = [carro1, carro2, moto1, moto2]

for veiculo in veiculos:
    veiculo.ligarMotor()
