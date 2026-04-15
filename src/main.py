from factoria_excel import FactoriaExcel
from genero import Genero
from pathlib import Path


def _mostrar_lista_etiquetada(titulo: str, valores: list[str], limite: int = 15) -> None:
    """
    Imprime una lista de textos de forma compacta.

    Si hay mas elementos que `limite`, muestra solo el inicio e indica
    cuantos quedan fuera para no saturar la consola.
    """
    print(titulo)
    if not valores:
        print("  []")
        return

    if len(valores) <= limite:
        print(" ", valores)
        return

    print(" ", valores[:limite], f"... (+{len(valores) - limite} mas)")


def main() -> None:
    ruta_proyecto = Path(__file__).resolve().parent.parent
    ruta_excel = ruta_proyecto / "data" / "frecuencia_nombres.xlsx"
    ruta_salida = ruta_proyecto / "data" / "nomenclator_salida.xlsx"
    nomenclator = FactoriaExcel.crear_nomenclator_desde_excel(str(ruta_excel))

    # Requisito 1: exportar la informacion agregada a Excel.
    nomenclator.generar_excel_nombres(str(ruta_salida))

    print("====================================================")
    print("REQUISITO 1 - Exportacion a Excel")
    print("====================================================")
    print("Archivo generado:", ruta_salida)
    print(f"Total de nombres cargados en memoria: {len(nomenclator.nombres)}")
    print()

    print("====================================================")
    print("REQUISITOS 2 Y 3 - Nombre mas frecuente y top N")
    print("====================================================")
    top_hombre = nomenclator.top_n_nombres(1, Genero.HOMBRE)
    top_mujer = nomenclator.top_n_nombres(1, Genero.MUJER)
    top_global_5 = nomenclator.top_n_nombres(5, None)

    print("Nombre masculino mas frecuente:", top_hombre[0].texto if top_hombre else None)
    print("Nombre femenino mas frecuente:", top_mujer[0].texto if top_mujer else None)
    print("Top 5 global:", [nombre.texto for nombre in top_global_5])
    print()

    print("====================================================")
    print("REQUISITO 4 - Frecuencia por inicial y decada")
    print("====================================================")
    freq_inicial_global = nomenclator.frecuencia_por_inicial(None)
    for inicial in sorted(freq_inicial_global)[:5]:
        print(f"Inicial {inicial}: {freq_inicial_global[inicial]}")
    print("(Mostradas solo las 5 primeras iniciales para no saturar salida)")
    print()

    print("====================================================")
    print("REQUISITO 5 - Letra mas frecuente por decada")
    print("====================================================")
    print("Global:", nomenclator.letra_mas_frecuente_por_decada(None))
    print("Hombres:", nomenclator.letra_mas_frecuente_por_decada(Genero.HOMBRE))
    print("Mujeres:", nomenclator.letra_mas_frecuente_por_decada(Genero.MUJER))
    print()

    print("====================================================")
    print("REQUISITO 6 - Simples vs compuestos")
    print("====================================================")
    print("Frecuencias globales por decada:", nomenclator.frecuencias_simples_compuestos_por_decada(None))
    print("Porcentajes globales por decada:", nomenclator.porcentaje_simples_compuestos_por_decada(None))
    print()

    print("====================================================")
    print("REQUISITO 7 - Longitud media por decada")
    print("====================================================")
    print("Global:", nomenclator.longitud_media_nombres_por_decada(None))
    print("Hombres:", nomenclator.longitud_media_nombres_por_decada(Genero.HOMBRE))
    print("Mujeres:", nomenclator.longitud_media_nombres_por_decada(Genero.MUJER))
    print()

    print("====================================================")
    print("REQUISITO 8 - Nombres presentes al menos n decadas")
    print("====================================================")
    n_req8 = 5
    nombres_req8_global = nomenclator.nombres_al_menos_n_decadas(n_req8, None)
    nombres_req8_hombres = nomenclator.nombres_al_menos_n_decadas(n_req8, Genero.HOMBRE)
    nombres_req8_mujeres = nomenclator.nombres_al_menos_n_decadas(n_req8, Genero.MUJER)
    _mostrar_lista_etiquetada(f"Global (n={n_req8}):", nombres_req8_global)
    _mostrar_lista_etiquetada(f"Hombres (n={n_req8}):", nombres_req8_hombres)
    _mostrar_lista_etiquetada(f"Mujeres (n={n_req8}):", nombres_req8_mujeres)
    print()

    print("====================================================")
    print("REQUISITO 9 - Moda inicial/olvido y moda reciente")
    print("====================================================")
    n_req9 = 3
    inicio_olvido_h = nomenclator.nombres_de_moda(n_req9, Genero.HOMBRE, modo="inicio_olvido")
    inicio_olvido_m = nomenclator.nombres_de_moda(n_req9, Genero.MUJER, modo="inicio_olvido")
    reciente_h = nomenclator.nombres_de_moda(n_req9, Genero.HOMBRE, modo="reciente")
    reciente_m = nomenclator.nombres_de_moda(n_req9, Genero.MUJER, modo="reciente")
    _mostrar_lista_etiquetada(f"Hombres moda inicial y olvido (n={n_req9}):", inicio_olvido_h)
    _mostrar_lista_etiquetada(f"Mujeres moda inicial y olvido (n={n_req9}):", inicio_olvido_m)
    _mostrar_lista_etiquetada(f"Hombres moda reciente (n={n_req9}):", reciente_h)
    _mostrar_lista_etiquetada(f"Mujeres moda reciente (n={n_req9}):", reciente_m)
    print()

    print("====================================================")
    print("REQUISITO 10 - Nombres que resurgen")
    print("====================================================")
    n_req10 = 2
    m_req10 = 2
    resurgen_h = nomenclator.nombres_resurgidos(n_req10, m_req10, Genero.HOMBRE)
    resurgen_m = nomenclator.nombres_resurgidos(n_req10, m_req10, Genero.MUJER)
    _mostrar_lista_etiquetada(f"Hombres que resurgen (n={n_req10}, m={m_req10}):", resurgen_h)
    _mostrar_lista_etiquetada(f"Mujeres que resurgen (n={n_req10}, m={m_req10}):", resurgen_m)
    print()

    print("====================================================")
    print("REQUISITO 11 - Tendencia de tantos por mil (grafica)")
    print("====================================================")
    nombres_grafica = ["ANTONIO", "MARIA CARMEN", "HUGO", "LUCIA"]
    ruta_grafica_tendencia = ruta_proyecto / "data" / "tendencia_tantos_por_mil.png"
    nomenclator.representar_tendencia_tantos_por_mil(
        nombres_objetivo=nombres_grafica,
        ruta_salida=str(ruta_grafica_tendencia),
        genero=None,
    )
    print("Nombres representados:", nombres_grafica)
    print("Grafica generada en:", ruta_grafica_tendencia)
    print()

    print("====================================================")
    print("REQUISITO 12 - Mayor incremento absoluto de tanto por mil")
    print("====================================================")
    top_incrementos = nomenclator.top_n_incremento_absoluto_tanto_por_mil(10, None)
    print("Top 10 incrementos:", top_incrementos)
    print()

    print("====================================================")
    print("REQUISITO 13 - Diversificacion por decada (top n)")
    print("====================================================")
    n_req13 = 10
    print(
        f"Suma top {n_req13} global:",
        nomenclator.suma_tantos_por_mil_top_n_por_decada(n_req13, None),
    )
    print(
        f"Suma top {n_req13} hombres:",
        nomenclator.suma_tantos_por_mil_top_n_por_decada(n_req13, Genero.HOMBRE),
    )
    print(
        f"Suma top {n_req13} mujeres:",
        nomenclator.suma_tantos_por_mil_top_n_por_decada(n_req13, Genero.MUJER),
    )
    print()

    print("====================================================")
    print("REQUISITO 14 - Grafica de diversificacion")
    print("====================================================")
    ruta_grafica_diversificacion = ruta_proyecto / "data" / "diversificacion_top10_global.png"
    nomenclator.representar_diversificacion_top_n(
        n=n_req13,
        ruta_salida=str(ruta_grafica_diversificacion),
        genero=None,
    )
    print("Grafica generada en:", ruta_grafica_diversificacion)


if __name__ == "__main__":
    main()
