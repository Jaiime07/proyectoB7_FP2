import math
import re
import sys
from typing import Dict, Tuple

try:
    import pandas as pd
except ModuleNotFoundError as exc:
    if exc.name == "pandas":
        raise ModuleNotFoundError(
            "No se encontro 'pandas' en el interprete activo.\n"
            f"Interprete actual: {sys.executable}\n"
            "Instalalo en este mismo interprete con:\n"
            f"\"{sys.executable}\" -m pip install pandas openpyxl"
        ) from exc
    raise

from genero import Genero
from nombre import Nombre
from nomenclator import Nomenclator
from registro_decada import RegistroDecada


class FactoriaExcel:
    """
    Factoria para construir un Nomenclator desde el Excel oficial.

    Lee las dos hojas:
    - Hombres
    - Mujeres
    """

    HOJAS_GENERO: Dict[str, Genero] = {
        "Hombres": Genero.HOMBRE,
        "Mujeres": Genero.MUJER,
    }

    @classmethod
    def crear_nomenclator_desde_excel(cls, ruta_excel: str) -> Nomenclator:
        nombres_por_clave: Dict[Tuple[str, Genero], Nombre] = {}

        for hoja, genero in cls.HOJAS_GENERO.items():
            df = pd.read_excel(ruta_excel, sheet_name=hoja, header=None)
            columnas_decada = cls._extraer_columnas_decada(df)

            # En el fichero, los datos reales empiezan en la fila 2:
            # fila 0 = etiqueta de decada, fila 1 = cabeceras del bloque.
            for fila_idx in range(2, len(df)):
                for col_base, decada in columnas_decada.items():
                    nombre_texto = cls._normalizar_texto(df.iat[fila_idx, col_base])
                    if not nombre_texto:
                        continue

                    frecuencia = cls._a_entero(df.iat[fila_idx, col_base + 1])
                    tanto_por_mil = cls._a_flotante(df.iat[fila_idx, col_base + 2])

                    clave = (nombre_texto, genero)
                    if clave not in nombres_por_clave:
                        nombres_por_clave[clave] = Nombre(nombre_texto, genero)

                    nombres_por_clave[clave].agregar_registro(
                        RegistroDecada(
                            decada=decada,
                            frecuencia_absoluta=frecuencia,
                            tanto_por_mil=tanto_por_mil,
                        )
                    )

        return Nomenclator(list(nombres_por_clave.values()))

    @staticmethod
    def _extraer_columnas_decada(df: pd.DataFrame) -> Dict[int, int]:
        columnas_decada: Dict[int, int] = {}

        for col_idx in range(1, df.shape[1], 3):
            texto_decada = df.iat[0, col_idx]
            decada = FactoriaExcel._extraer_decada(texto_decada)
            if decada is not None:
                columnas_decada[col_idx] = decada

        return columnas_decada

    @staticmethod
    def _extraer_decada(texto: object) -> int | None:
        if texto is None or (isinstance(texto, float) and math.isnan(texto)):
            return None

        txt = str(texto).upper()
        anios = re.findall(r"\d{4}", txt)
        if not anios:
            return None

        primer_anio = int(anios[0])

        # "ANTES DE 1930" no representa una decada exacta en el texto.
        # Lo tratamos como 1920 para mantener una serie temporal ordenada.
        if "ANTES DE" in txt:
            return primer_anio - 10

        return primer_anio

    @staticmethod
    def _normalizar_texto(valor: object) -> str:
        if valor is None or (isinstance(valor, float) and math.isnan(valor)):
            return ""
        return str(valor).strip()

    @staticmethod
    def _a_entero(valor: object) -> int:
        if valor is None or (isinstance(valor, float) and math.isnan(valor)):
            return 0
        return int(round(float(valor)))

    @staticmethod
    def _a_flotante(valor: object) -> float:
        if valor is None or (isinstance(valor, float) and math.isnan(valor)):
            return 0.0
        return float(valor)
