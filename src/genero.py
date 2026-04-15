from enum import Enum  
# Enumeration permite crear un grupo cerrado de valores constantes y predefinidos

class Genero(Enum):
    """Enumeración para asegurar que los géneros están controlados."""
    HOMBRE = "Hombre"
    MUJER = "Mujer"