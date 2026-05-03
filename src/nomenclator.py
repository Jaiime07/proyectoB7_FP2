import pandas as pd
from typing import Dict, List, Tuple

from genero import Genero
from nombre import Nombre


class Nomenclator:
    """Motor de analisis estadistico y exportacion de la coleccion de nombres."""

    def __init__(self, nombres: List[Nombre]):
        self.nombres: List[Nombre] = nombres

  

    def _nombres_filtrados(self, genero: Genero | None = None) -> List[Nombre]:
        """
        Devuelve la coleccion de nombres filtrada por genero.

        Si `genero` es `None`, retorna todos los nombres del nomenclator.
        Este helper evita repetir la misma logica de filtrado en cada metodo.
        """
        if genero is None:
            return self.nombres
        return [nombre for nombre in self.nombres if nombre.genero == genero]

    def _decadas_ordenadas(self, genero: Genero | None = None) -> List[int]:
        """
        Obtiene todas las decadas presentes en el conjunto filtrado por genero.

        La salida esta ordenada de menor a mayor para asegurar un recorrido
        temporal consistente en todas las funciones analiticas.
        """
        decadas: set[int] = set()
        for nombre in self._nombres_filtrados(genero):
            decadas.update(nombre.registros.keys())
        return sorted(decadas)

    # --------------------------------------------------------
    # EXPORTACION
    # --------------------------------------------------------

    def generar_excel_nombres(self, ruta_salida: str) -> None:
        
        decadas_set = set()
        for nombre in self.nombres:
            decadas_set.update(nombre.registros.keys())

        decadas_ordenadas = sorted(list(decadas_set))

        filas_datos = []
        for nombre in self.nombres:
            fila = {
                "Nombre": nombre.texto,
                "Genero": nombre.genero.value,
                "Frecuencia_Total": nombre.frecuencia_acumulada,
            }

            for decada in decadas_ordenadas:
                if decada in nombre.registros:
                    fila[str(decada)] = nombre.registros[decada].frecuencia_absoluta
                else:
                    fila[str(decada)] = 0

            filas_datos.append(fila)

        df = pd.DataFrame(filas_datos)
        df.to_excel(ruta_salida, index=False)

    
    # Requisitos 2 y 3 (para el requisito 2 usar n=1)
    def top_n_nombres(self, n: int, genero: Genero | None = None) -> List[Nombre]:
        
        nombres_validos = self._nombres_filtrados(genero)

        nombres_ordenados = sorted(
            nombres_validos,
            key=lambda x: x.frecuencia_acumulada,
            reverse=True,
        )

        return nombres_ordenados[:n]


    # Requisito 4
    def frecuencia_por_inicial(self, genero: Genero | None = None) -> Dict[str, List[Tuple[int, int]]]:
       
        nombres_validos = self._nombres_filtrados(genero)

        acumulador: Dict[str, Dict[int, int]] = {}

        for nombre in nombres_validos:
            inicial = nombre.texto[0].upper()

            if inicial not in acumulador:
                acumulador[inicial] = {}

            for decada, registro in nombre.registros.items():
                if decada not in acumulador[inicial]:
                    acumulador[inicial][decada] = 0
                acumulador[inicial][decada] += registro.frecuencia_absoluta

        resultado: Dict[str, List[Tuple[int, int]]] = {}
        for inicial, decadas_dict in acumulador.items():
            resultado[inicial] = sorted(decadas_dict.items())

        return resultado

    # Requisito 5
    def letra_mas_frecuente_por_decada(self, genero: Genero | None = None) -> Dict[int, Tuple[str, float]]:
        
        datos_iniciales = self.frecuencia_por_inicial(genero)

        stats_decada: Dict[int, dict] = {}

        for letra, lista_tuplas in datos_iniciales.items():
            for decada, freq in lista_tuplas:
                if decada not in stats_decada:
                    stats_decada[decada] = {"total": 0, "max_freq": -1, "max_letra": ""}

                stats_decada[decada]["total"] += freq

                if freq > stats_decada[decada]["max_freq"]:
                    stats_decada[decada]["max_freq"] = freq
                    stats_decada[decada]["max_letra"] = letra

        resultado: Dict[int, Tuple[str, float]] = {}
        for decada, stats in stats_decada.items():
            total = stats["total"]
            if total > 0:
                porcentaje = (stats["max_freq"] / total) * 100
            else:
                porcentaje = 0.0

            resultado[decada] = (stats["max_letra"], round(porcentaje, 2))

        return resultado


    # REQUISITOS 6 (6.1 y 6.2)    
    def frecuencias_simples_compuestos_por_decada(
        self, genero: Genero | None = None
    ) -> Dict[int, Tuple[int, int]]:
        
        acumulado: Dict[int, List[int]] = {}

        for nombre in self._nombres_filtrados(genero):
            es_compuesto = len(nombre.texto.split()) >= 2
            for decada, registro in nombre.registros.items():
                if decada not in acumulado:
                    acumulado[decada] = [0, 0]

                if es_compuesto:
                    acumulado[decada][1] += registro.frecuencia_absoluta
                else:
                    acumulado[decada][0] += registro.frecuencia_absoluta
                    
        resultado_ordenado = {}
        decadas_ordenadas = sorted(acumulado.keys())
        
        for decada in decadas_ordenadas:
            lista_frecuencias = acumulado[decada]
            tupla_frecuencias = tuple(lista_frecuencias)

            resultado_ordenado[decada] = tupla_frecuencias

        return resultado_ordenado


    def porcentaje_simples_compuestos_por_decada(
        self, genero: Genero | None = None
    ) -> List[Tuple[int, float, float]]:
        
        frecuencias = self.frecuencias_simples_compuestos_por_decada(genero)
        resultado: List[Tuple[int, float, float]] = []

        for decada in sorted(frecuencias):
            freq_simple, freq_compuesto = frecuencias[decada]
            total = freq_simple + freq_compuesto
            if total == 0:
                porcentaje_simple = 0.0
                porcentaje_compuesto = 0.0
            else:
                porcentaje_simple = round((freq_simple / total) * 100, 2)
                porcentaje_compuesto = round((freq_compuesto / total) * 100, 2)

            resultado.append((decada, porcentaje_simple, porcentaje_compuesto))

        return resultado

    def longitud_media_nombres_por_decada(self, genero: Genero | None = None) -> List[Tuple[int, float]]:
        """
        Requisito 7.
        """
        suma_longitudes_ponderada: Dict[int, int] = {}
        suma_frecuencias: Dict[int, int] = {}

        for nombre in self._nombres_filtrados(genero):
            longitud = len(nombre.texto.replace(" ", ""))
            for decada, registro in nombre.registros.items():
                if decada not in suma_longitudes_ponderada:
                    suma_longitudes_ponderada[decada] = 0
                    suma_frecuencias[decada] = 0

                suma_longitudes_ponderada[decada] += longitud * registro.frecuencia_absoluta
                suma_frecuencias[decada] += registro.frecuencia_absoluta

        resultado: List[Tuple[int, float]] = []
        for decada in sorted(suma_longitudes_ponderada):
            total_freq = suma_frecuencias[decada]
            media = 0.0 if total_freq == 0 else suma_longitudes_ponderada[decada] / total_freq
            resultado.append((decada, round(media, 2)))

        return resultado

    def nombres_al_menos_n_decadas(self, n: int, genero: Genero | None = None) -> List[str]:
        """
        Requisito 8.
        """
        if n <= 0:
            return sorted(nombre.texto for nombre in self._nombres_filtrados(genero))

        candidatos: List[str] = []
        for nombre in self._nombres_filtrados(genero):
            if len(nombre.registros) >= n:
                candidatos.append(nombre.texto)

        return sorted(candidatos)

    # Requisitos 9 y 10
    def nombres_de_moda(
        self,
        n: int,
        genero: Genero | None = None,
        modo: str = "inicio_olvido",
    ) -> List[str]:
        decadas = self._decadas_ordenadas(genero)
        if not decadas:
            return []

        n = min(n, len(decadas))
        decadas_iniciales = decadas[:n] 
        decadas_finales = decadas[-n:] 

        resultado: List[str] = []

        for nombre in self._nombres_filtrados(genero):
            
            decadas_del_nombre = list(nombre.registros.keys())
            if not decadas_del_nombre:
                continue

            # 9: decadas iniciales
            if modo == "inicio_olvido":
                aparece_al_principio = decadas[0] in decadas_del_nombre
                
                nunca_salio_del_inicio = all(d in decadas_iniciales for d in decadas_del_nombre)

                if aparece_al_principio and nunca_salio_del_inicio:
                    resultado.append(nombre.texto)

            # 10: ultimas decadas
            elif modo == "reciente":
                aparece_al_final = decadas[-1] in decadas_del_nombre
                
                siempre_estuvo_al_final = all(d in decadas_finales for d in decadas_del_nombre)

                if aparece_al_final and siempre_estuvo_al_final:
                    resultado.append(nombre.texto)

        return sorted(resultado)

    # Requisito 11
    def nombres_resurgidos(
        self, n: int, m: int, genero: Genero | None = None
    ) -> List[str]:
        """
        Requisito 11.
        - estuvieron de moda al menos `n` decadas seguidas,
        - desaparecieron al menos `m` decadas seguidas,
        - y mas tarde reaparecieron.
        """
        if n <= 0 or m <= 0:
            return []

        decadas = self._decadas_ordenadas(genero)
        if not decadas:
            return []

        nombre_a_indice = {decada: idx for idx, decada in enumerate(decadas)} #Crea un diccionario que se ve así: {1920: 0, 1930: 1, 1940: 2, 1950: 3...}.
        resultado: List[str] = []

        for nombre in self._nombres_filtrados(genero):
            presentes = [0] * len(decadas) # Por cada nombre del Excel, crea una lista llamada presentes completamente llena de ceros. Si hay 11 décadas en total en el Excel, crea esto:
                                            # [0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0
            for decada in nombre.registros:
                if decada in nombre_a_indice:
                    presentes[nombre_a_indice[decada]] = 1

            if self._cumple_patron_resurgimiento(presentes, n, m):
                resultado.append(nombre.texto)

        return sorted(resultado)

    @staticmethod
    def _cumple_patron_resurgimiento(presentes: List[int], n: int, m: int) -> bool:
        """
        Comprueba el patron de resurgimiento en una secuencia binaria.
        """
        i = 0
        longitud = len(presentes)
        # Empieza a leer la lista de unos y ceros desde la posición 0 (i = 0).
        while i < longitud:
            if presentes[i] == 1:
                inicio_ones = i

                while i < longitud and presentes[i] == 1:
                    i += 1

                fin_ones = i - 1
                tam_ones = fin_ones - inicio_ones + 1

                if tam_ones >= n:
                    inicio_ceros = i

                    while i < longitud and presentes[i] == 0:
                        i += 1

                    fin_ceros = i - 1
                    tam_ceros = fin_ceros - inicio_ceros + 1 if inicio_ceros <= fin_ceros else 0


                    if tam_ceros >= m and i < longitud and 1 in presentes[i:]: # 1 in presentes[i:]: ¿Queda por lo menos UN número 1 en la parte de la lista que nos falta por leer?
                        return True
                    
            else:
                i += 1

        return False


    def tendencia_tantos_por_mil(
        self, nombres_objetivo: List[str], genero: Genero | None = None
    ) -> Dict[str, List[Tuple[int, float]]]: 
        '''Requisito 12 (parte de cálculo)'''
        
        # 1. Sacamos todas las décadas ordenadas. Si no hay datos, devolvemos vacío.
        decadas = self._decadas_ordenadas(genero)
        if not decadas:
            return {}

        # Normalizamos los nombres que nos piden buscar (mayúsculas y sin espacios extra)
        nombres_buscados = [n.upper().strip() for n in nombres_objetivo]

        series_temporales = {}

        # 2. Recorremos (filtrados por género si hace falta)
        for nombre in self._nombres_filtrados(genero):
            
            if nombre.texto.upper().strip() not in nombres_buscados:
                continue

            # 3. Decidimos qué nombre ponerle a la "etiqueta" (clave) de la gráfica
            # Si estamos mezclando géneros (genero is None), aclaramos de quién es.
            if genero is None:
                etiqueta = f"{nombre.texto} ({nombre.genero.value})"
            else:
                etiqueta = nombre.texto

            # 4. Construimos la lista de puntos (década, valor_tanto_por_mil)
            puntos = []
            for decada in decadas:
                if decada in nombre.registros:
                    # Si el nombre existía en esa década, cogemos su valor
                    valor = nombre.registros[decada].tanto_por_mil
                else:
                    # Si no existía (ej: nadie se llamaba Hugo en 1920), el valor es 0
                    valor = 0.0
                
                puntos.append((decada, valor))

            # 5. Guardamos la lista de puntos terminada en nuestro diccionario
            series_temporales[etiqueta] = puntos

        return series_temporales

    def representar_tendencia_tantos_por_mil(
        self,
        nombres_objetivo: List[str],
        ruta_salida: str,
        genero: Genero | None = None,
    ) -> str:
        """
        Requisito 12 (parte grafica).

        Genera una grafica de lineas con la evolucion del tanto por mil para
        la lista de nombres indicada y la guarda en `ruta_salida`.
        """
        import matplotlib
        matplotlib.use("Agg")
        import matplotlib.pyplot as plt

        series = self.tendencia_tantos_por_mil(nombres_objetivo, genero)
        if not series:
            raise ValueError("No se encontraron nombres para representar la tendencia.")

        plt.figure(figsize=(11, 6))
        for etiqueta, puntos in series.items():
            decadas = [d for d, _ in puntos]
            valores = [v for _, v in puntos]
            plt.plot(decadas, valores, marker="o", linewidth=2, label=etiqueta)

        plt.title("Tendencia de tanto por mil por nombre")
        plt.xlabel("Decada")
        plt.ylabel("Tanto por mil")
        plt.grid(True, linestyle="--", alpha=0.35)
        plt.legend()
        plt.tight_layout()
        plt.savefig(ruta_salida, dpi=150)
        plt.close()
        return ruta_salida

    def top_n_incremento_absoluto_tanto_por_mil(
        self, n: int, genero: Genero | None = None
    ) -> List[Tuple[str, str, int, int, float]]:
        """
        Requisito 13.

        Devuelve los `n` nombres con mayor incremento absoluto de tanto por mil
        entre dos decadas consecutivas.

        Cada elemento contiene:
        `(nombre, genero, decada_origen, decada_destino, incremento)`.
        """
        if n <= 0:
            return []

        decadas = self._decadas_ordenadas(genero)
        if len(decadas) < 2:
            return []

        incrementos: List[Tuple[str, str, int, int, float]] = []

        for nombre in self._nombres_filtrados(genero):
            mejor_incremento = 0.0
            mejor_desde = decadas[0]
            mejor_hasta = decadas[1]

            for i in range(len(decadas) - 1):
                d1 = decadas[i]
                d2 = decadas[i + 1]
                v1 = nombre.registros[d1].tanto_por_mil if d1 in nombre.registros else 0.0
                v2 = nombre.registros[d2].tanto_por_mil if d2 in nombre.registros else 0.0
                incremento = v2 - v1

                if incremento > mejor_incremento:
                    mejor_incremento = incremento
                    mejor_desde = d1
                    mejor_hasta = d2

            if mejor_incremento > 0:
                incrementos.append(
                    (
                        nombre.texto,
                        nombre.genero.value,
                        mejor_desde,
                        mejor_hasta,
                        round(mejor_incremento, 3),
                    )
                )

        incrementos_ordenados = sorted(incrementos, key=lambda x: x[4], reverse=True)
        return incrementos_ordenados[:n]

    def suma_tantos_por_mil_top_n_por_decada(
        self, n: int, genero: Genero | None = None
    ) -> Dict[int, float]:
        """
        Requisito 14.

        Para cada decada devuelve la suma de los tanto por mil de los `n`
        nombres mas comunes de esa decada, segun frecuencia absoluta.
        """
        if n <= 0:
            return {}

        info_decadas: Dict[int, List[Tuple[int, float]]] = {}

        for nombre in self._nombres_filtrados(genero):
            for decada, registro in nombre.registros.items():
                if decada not in info_decadas:
                    info_decadas[decada] = []
                info_decadas[decada].append(
                    (registro.frecuencia_absoluta, registro.tanto_por_mil)
                )

        resultado: Dict[int, float] = {}
        for decada, valores in info_decadas.items():
            top_decada = sorted(valores, key=lambda x: x[0], reverse=True)[:n]
            suma = sum(tanto_por_mil for _, tanto_por_mil in top_decada)
            resultado[decada] = round(suma, 3)

        return dict(sorted(resultado.items()))
    

    def representar_diversificacion_top_n(
        self,
        n: int,
        ruta_salida: str,
        genero: Genero | None = None,
    ) -> str:
        """
        Requisito 15.

        Representa graficamente (decada -> suma de tanto por mil de top `n`)
        usando la funcion `suma_tantos_por_mil_top_n_por_decada`.
        """
        import matplotlib
        matplotlib.use("Agg")
        import matplotlib.pyplot as plt

        valores = self.suma_tantos_por_mil_top_n_por_decada(n, genero)
        if not valores:
            raise ValueError("No hay datos para representar la diversificacion.")

        decadas = list(valores.keys())
        sumas = list(valores.values())

        plt.figure(figsize=(11, 6))
        plt.plot(decadas, sumas, marker="o", linewidth=2, color="#2a6f97")
        plt.title(f"Diversificacion: suma de tanto por mil del top {n} por decada")
        plt.xlabel("Decada")
        plt.ylabel("Suma de tanto por mil")
        plt.grid(True, linestyle="--", alpha=0.35)
        plt.tight_layout()
        plt.savefig(ruta_salida, dpi=150)
        plt.close()
        return ruta_salida
