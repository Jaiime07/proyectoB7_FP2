from typing import Dict
from genero import Genero
from registro_decada import RegistroDecada

class Nombre:
    """Clase principal que representa a un nombre y su evolución histórica."""
    
    def __init__(self, texto: str, genero: Genero):
        self.texto: str = texto
        self.genero: Genero = genero
        # Diccionario con la década (int) como clave
        self.registros: Dict[int, RegistroDecada] = {}

    def agregar_registro(self, registro: RegistroDecada) -> None:
        """Añade o actualiza el registro de una década."""
        self.registros[registro.decada] = registro

    @property
    def frecuencia_acumulada(self) -> int:
        """Suma de las frecuencias absolutas de todas las décadas registradas."""
        return sum(registro.frecuencia_absoluta for registro in self.registros.values())