class Futbolista:

    def __init__(self, nombre, equipo, goles=0):
        self.nombre = nombre
        self.equipo = equipo
        self.goles = goles

    def anotar_gol(self):
        self.goles += 1

    def mostrar_informacion(self):
        print(f"Jugador: {self.nombre}")
        print(f"Equipo: {self.equipo}")
        print(f"Goles: {self.goles}")


jugador1 = Futbolista("Cristiano Ronaldo (CR7)", "Al-Nassr", 986)
jugador2 = Futbolista("Lionel Messi", "Inter Miami", 937)

jugador1.anotar_gol()

jugador1.mostrar_informacion()
jugador2.mostrar_informacion()