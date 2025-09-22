class Perro:
    def __init__(self, nombre, raza, color, ojo_color, altura, anchura, peso):
        self.__nombre = nombre
        self.__raza = raza
        self.__color = color
        self.__ojo_color = ojo_color
        self.__altura = altura
        self.__anchura = anchura
        self.__peso = peso

    # Getters
    def get_nombre(self):
        return self.__nombre

    def get_raza(self):
        return self.__raza

    def get_color(self):
        return self.__color

    def get_ojo_color(self):
        return self.__ojo_color

    def get_altura(self):
        return self.__altura

    def get_anchura(self):
        return self.__anchura

    def get_peso(self):
        return self.__peso

    # Setters
    def set_nombre(self, nombre):
        self.__nombre = nombre

    def set_raza(self, raza):
        self.__raza = raza

    def set_color(self, color):
        self.__color = color

    def set_ojo_color(self, ojo_color):
        self.__ojo_color = ojo_color

    def set_altura(self, altura):
        self.__altura = altura

    def set_anchura(self, anchura):
        self.__anchura = anchura

    def set_peso(self, peso):
        self.__peso = peso

    # Comportamientos
    def menear(self):
        print(f"{self.__nombre} está meneando la cola.")

    def ladrar(self):
        print(f"{self.__nombre} está ladrando.")

    def comer(self, comida):
        print(f"{self.__nombre} está comiendo {comida}.")