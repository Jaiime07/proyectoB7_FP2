from dataclasses import dataclass

@dataclass
class RegistroDecada:
    """Contenedor de los datos de un nombre en una década concreta."""
    decada: int
    frecuencia_absoluta: int
    tanto_por_mil: float