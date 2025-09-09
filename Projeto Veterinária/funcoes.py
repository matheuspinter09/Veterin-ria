class Animal:
    def __init__(self, nome, peso):
        self.nome = nome
        self.peso = peso

    def __str__(self):
        return f"Nome: {self.nome}, Peso: {self.peso}kg"

class Cachorro(Animal):
    def __init__(self, nome, peso):
        super().__init__(nome, peso)

    def __str__(self):
        return f"[Cachorro] {super().__str__()}"


class Gato(Animal):
    def __init__(self, nome, peso):
        super().__init__(nome, peso)

    def __str__(self):
        return f"[Gato] {super().__str__()}"