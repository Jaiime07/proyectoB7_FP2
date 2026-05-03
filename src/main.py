from factoria_excel import FactoriaExcel
from genero import Genero
from pathlib import Path


def format_list(lista: list, limite: int = 6) -> str:
    """
    Acorta una lista para la consola y añade el contador de elementos ocultos.
    Ejemplo: ['A', 'B', 'C', ...] (+15 más)
    """
    if not lista:
        return "[]"
    if len(lista) <= limite:
        return str(lista)
    
    elementos_visibles = str(lista[:limite])[:-1] # Quitamos el corchete de cierre ']'
    return f"{elementos_visibles}, ...] (+{len(lista) - limite} más)"


def main() -> None:
    ruta_proyecto = Path(__file__).resolve().parent.parent
    ruta_excel = ruta_proyecto / "data" / "frecuencia_nombres.xlsx"
    ruta_salida = ruta_proyecto / "data" / "nomenclator_salida.xlsx"
    
    # 1. Carga inicial del Nomenclator
    nomenclator = FactoriaExcel.crear_nomenclator_desde_excel(str(ruta_excel))

    # --- CABECERA ---
    print("\n***\n")
    print("# 📊 Resultados del Análisis del Nomenclátor (Boletín 7)\n")
    print("📁 **Datos del sistema:**")
    print(f"* **Total de nombres cargados en memoria:** {len(nomenclator.nombres)}\n")
    print("---\n")

    # --- REQUISITO 1 ---
    print("### 🟢 Requisito 1: Exportación de la información a Excel")
    nomenclator.generar_excel_nombres(str(ruta_salida))
    print(f"* 📄 **Archivo generado con éxito en:** {ruta_salida}\n")
    print("---\n")

    # --- REQUISITO 2 ---
    print("### 🟢 Requisito 2: Nombre más frecuente por género")
    top_hombre = nomenclator.top_n_nombres(1, Genero.HOMBRE)
    top_mujer = nomenclator.top_n_nombres(1, Genero.MUJER)
    print(f"* 👨 **Hombre:** {top_hombre[0].texto if top_hombre else 'N/A'}")
    print(f"* 👩 **Mujer:** {top_mujer[0].texto if top_mujer else 'N/A'}\n")
    print("---\n")

    # --- REQUISITO 3 ---
    print("### 🟢 Requisito 3: Top N nombres más usados en el histórico")
    top_global_5 = nomenclator.top_n_nombres(5, None)
    nombres_top_5 = [nombre.texto for nombre in top_global_5]
    print(f"* 🏆 **Top 5 Global:** {nombres_top_5}\n")
    print("---\n")

    # --- REQUISITO 4 ---
    print("### 🟢 Requisito 4: Frecuencia por inicial y década")
    print("*(Se muestran solo las 5 primeras letras para no saturar la salida)*")
    freq_inicial = nomenclator.frecuencia_por_inicial(None)
    for inicial in sorted(freq_inicial)[:5]:
        print(f"* **Inicial {inicial}:** {freq_inicial[inicial]}")
    print("\n---\n")

    # --- REQUISITO 5 ---
    print("### 🟢 Requisito 5: Letra más frecuente y su porcentaje por década")
    print(f"* 🌍 **Global:** {nomenclator.letra_mas_frecuente_por_decada(None)}")
    print(f"* 👨 **Hombres:** {nomenclator.letra_mas_frecuente_por_decada(Genero.HOMBRE)}")
    print(f"* 👩 **Mujeres:** {nomenclator.letra_mas_frecuente_por_decada(Genero.MUJER)}\n")
    print("---\n")

    # --- REQUISITO 6 ---
    print("### 🟢 Requisito 6: Evolución de nombres simples vs compuestos")
    print(f"* 🔢 **Frecuencias globales (Simples, Compuestos):** {nomenclator.frecuencias_simples_compuestos_por_decada(None)}")
    print(f"* 📊 **Porcentajes globales (Año, % Simple, % Compuesto):** {nomenclator.porcentaje_simples_compuestos_por_decada(None)}\n")
    print("---\n")

    # --- REQUISITO 7 ---
    print("### 🟢 Requisito 7: Longitud media de los nombres por década")
    print(f"* 🌍 **Global:** {nomenclator.longitud_media_nombres_por_decada(None)}")
    print(f"* 👨 **Hombres:** {nomenclator.longitud_media_nombres_por_decada(Genero.HOMBRE)}")
    print(f"* 👩 **Mujeres:** {nomenclator.longitud_media_nombres_por_decada(Genero.MUJER)}\n")
    print("---\n")

    # --- REQUISITO 8 ---
    n_req8 = 5
    print(f"### 🟢 Requisito 8: Nombres presentes al menos n décadas (n={n_req8})")
    print(f"* 🌍 **Global:** {format_list(nomenclator.nombres_al_menos_n_decadas(n_req8, None), 6)}")
    print(f"* 👨 **Hombres:** {format_list(nomenclator.nombres_al_menos_n_decadas(n_req8, Genero.HOMBRE), 6)}")
    print(f"* 👩 **Mujeres:** {format_list(nomenclator.nombres_al_menos_n_decadas(n_req8, Genero.MUJER), 6)}\n")
    print("---\n")

    # --- REQUISITO 9 ---
    n_req9 = 3
    print(f"### 🟢 Requisito 9: Moda inicial y posterior paso al olvido (n={n_req9})")
    print(f"* 👨 **Hombres:** {nomenclator.nombres_de_moda(n_req9, Genero.HOMBRE, modo='inicio_olvido')}")
    print(f"* 👩 **Mujeres:** {nomenclator.nombres_de_moda(n_req9, Genero.MUJER, modo='inicio_olvido')}\n")
    print("---\n")

    # --- REQUISITO 10 ---
    print(f"### 🟢 Requisito 10: Nombres de moda reciente (n={n_req9})")
    print(f"* 👨 **Hombres:** {format_list(nomenclator.nombres_de_moda(n_req9, Genero.HOMBRE, modo='reciente'), 8)}")
    print(f"* 👩 **Mujeres:** {format_list(nomenclator.nombres_de_moda(n_req9, Genero.MUJER, modo='reciente'), 8)}\n")
    print("---\n")

    # --- REQUISITO 11 ---
    n_req11 = 2
    m_req11 = 2
    print(f"### 🟢 Requisito 11: Nombres que resurgen (n={n_req11}, m={m_req11})")
    print("*(Estuvieron de moda 2 décadas, desaparecieron 2 décadas y reaparecieron)*")
    print(f"* 👨 **Hombres:** {nomenclator.nombres_resurgidos(n_req11, m_req11, Genero.HOMBRE)}")
    print(f"* 👩 **Mujeres:** {nomenclator.nombres_resurgidos(n_req11, m_req11, Genero.MUJER)}\n")
    print("---\n")

    # --- REQUISITO 12 ---
    nombres_grafica = ["ANTONIO", "MARIA CARMEN", "HUGO", "LUCIA"]
    ruta_grafica_tendencia = ruta_proyecto / "data" / "tendencia_tantos_por_mil.png"
    nomenclator.representar_tendencia_tantos_por_mil(nombres_grafica, str(ruta_grafica_tendencia), None)
    
    print("### 🟢 Requisito 12: Gráfica de tendencia de tantos por mil")
    print(f"* 🔍 **Nombres representados:** {nombres_grafica}")
    print(f"* 📈 **Archivo generado con éxito en:** {ruta_grafica_tendencia}\n")
    print("---\n")

    # --- REQUISITO 13 ---
    print("### 🟢 Requisito 13: Mayor incremento absoluto de tanto por mil (Top 10)")
    print("*(Nombre, Género, Década_Origen, Década_Destino, Incremento)*")
    top_incrementos = nomenclator.top_n_incremento_absoluto_tanto_por_mil(10, None)
    for i, inc in enumerate(top_incrementos, 1):
        # inc es una tupla: (nombre, genero, dec_origen, dec_destino, incremento)
        print(f"{i}. `('{inc[0]}', '{inc[1]}', {inc[2]}, {inc[3]}, +{inc[4]})`")
    print("\n---\n")

    # --- REQUISITO 14 ---
    n_req14 = 10
    print(f"### 🟢 Requisito 14: Diversificación - Suma tantos por mil del top {n_req14}")
    print(f"* 🌍 **Global:** {nomenclator.suma_tantos_por_mil_top_n_por_decada(n_req14, None)}")
    print(f"* 👨 **Hombres:** {nomenclator.suma_tantos_por_mil_top_n_por_decada(n_req14, Genero.HOMBRE)}")
    print(f"* 👩 **Mujeres:** {nomenclator.suma_tantos_por_mil_top_n_por_decada(n_req14, Genero.MUJER)}\n")
    print("---\n")

    # --- REQUISITO 15 ---
    ruta_grafica_div = ruta_proyecto / "data" / "diversificacion_top10_global.png"
    nomenclator.representar_diversificacion_top_n(n_req14, str(ruta_grafica_div), None)
    
    print("### 🟢 Requisito 15: Gráfica de diversificación")
    print(f"* 📈 **Archivo generado con éxito en:** {ruta_grafica_div}\n")
    print("***\n")


if __name__ == "__main__":
    main()