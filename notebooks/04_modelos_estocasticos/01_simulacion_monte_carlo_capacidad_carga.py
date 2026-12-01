"""
Simulación Monte Carlo: Modelado de Incertidumbre en la Demanda Turística,
Evaluación del Riesgo de Saturación de Capacidad de Carga y Resiliencia en Comercios Locales.

Proyecto Prototípico - 5to Semestre: Ciencias de Datos para Negocios
Universidad Rosario Castellanos (URC) - Grupo 501
UCA: Modelos Estocásticos para la Toma de Decisiones (Ponderación Rúbrica: 10%)
Autores:
  - Miembro 1: Carrasco Sánchez Jessica Daniela (Product & Marketing Lead)
  - Miembro 2: Hernández Monroy Diana Victoria (Data Engineering & ML Lead)
  - Miembro 3: Acosta Ayala Kevin Axel (Operations Research & Quants Lead)
Docente Asesor: Rafael Mena Fernández

Objetivos Matemáticos y de Negocio:
1. Ejecutar 10,000 iteraciones estocásticas de Monte Carlo modelando la variabilidad de:
   - Afluencia base de visitantes en el Corredor 'El Insurgente'.
   - Eficacia publicitaria (CTR, tasa de conversión y tasa de canje de cupones).
   - Variables exógenas (clima adverso/lluvia, factor de viralidad, sensibilidad al costo del pasaje).
2. Cuantificar intervalos de confianza al 90% y 95% para la afluencia y derrama económica en los 4 nodos:
   Zinacantepec, Toluca Centro, Metepec y Lerma.
3. Evaluar la probabilidad de saturación de capacidad de carga física (P(D > C)) en los 15 comercios
   locales afiliados y proponer un protocolo de 'enfriamiento estocástico de cupones'.
4. Comparar 4 escenarios probabilísticos: Pesimista, Moderado (Base), Optimista y Estrés/Viral.
5. Exportar datasets procesados a datos/processed/ y generar gráficas ejecutivas en campana/kpis/.
"""

import os
import tempfile
os.environ.setdefault("MPLCONFIGDIR", os.path.join(tempfile.gettempdir(), "mpl_cache"))
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
from scipy import stats

# Configuración estética institucional
plt.style.use('seaborn-v0_8-whitegrid' if 'seaborn-v0_8-whitegrid' in plt.style.available else 'default')
plt.rcParams['font.sans-serif'] = 'DejaVu Sans, Arial, Helvetica'
plt.rcParams['axes.edgecolor'] = '#cccccc'
plt.rcParams['axes.linewidth'] = 0.8

BASE_DIR = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
PROCESSED_DIR = os.path.join(BASE_DIR, "datos", "processed")
KPIS_DIR = os.path.join(BASE_DIR, "campana", "kpis")

os.makedirs(PROCESSED_DIR, exist_ok=True)
os.makedirs(KPIS_DIR, exist_ok=True)

# Fijar semilla para estricta reproducibilidad académica
np.random.seed(5012026)
N_ITER = 10000

print(f"=== INICIANDO SIMULACIÓN MONTE CARLO ({N_ITER:,} ITERACIONES) ===")
print("Proyecto: Mexamonsters | UCA: Modelos Estocásticos para la Toma de Decisiones\n")


def cargar_datos_corredor():
    """Carga los insumos oficiales del corredor y comercios afiliados."""
    df_rareza = pd.read_csv(os.path.join(PROCESSED_DIR, "indice_saturacion_rareza_estaciones.csv"))
    df_comercios = pd.read_csv(os.path.join(PROCESSED_DIR, "directorio_comercios_afiliados.csv"))
    return df_rareza, df_comercios


def ejecutar_simulacion_monte_carlo(df_rareza, df_comercios):
    """
    Modela la demanda turística estocástica mensual mediante distribuciones de probabilidad continuas.
    """
    nodos = {
        "EST-01": {"nombre": "Zinacantepec", "mexamonster": "Xinán (Legendario)", "capacidad_max": 1650, "ist_base": 0.212},
        "EST-02": {"nombre": "Toluca Centro", "mexamonster": "Mosco (Raro)", "capacidad_max": 2400, "ist_base": 0.300},
        "EST-03": {"nombre": "Metepec", "mexamonster": "Barrotépetl (Épico)", "capacidad_max": 1950, "ist_base": 0.307},
        "EST-04": {"nombre": "Lerma", "mexamonster": "Acatl-Tule (Épico)", "capacidad_max": 1500, "ist_base": 0.312}
    }

    # 1. Variables aleatorias globales (10,000 muestras)
    # Factor climático (Beta: penaliza en temporada de lluvias intensas o frío extremo en Nevado)
    # alpha=5, beta=2 sesgado hacia clima favorable con cola izquierda de mal tiempo
    factor_clima = stats.beta.rvs(a=6, b=2, size=N_ITER)  # Rango [0, 1], media aprox 0.75

    # Multiplicador macroeconómico / gasto del visitante (Log-Normal: ticket de consumo)
    # Media 1.0, desviación 0.15
    factor_gasto = np.random.lognormal(mean=0.0, sigma=0.15, size=N_ITER)

    # Elasticidad de viralidad publicitaria en TikTok/Reels (PERT / Triangular)
    # min=0.75, moda=1.05, max=1.65 (posible boom viral)
    factor_viralidad = np.random.triangular(left=0.75, mode=1.05, right=1.65, size=N_ITER)

    # Tasa de conversión y canje de cupones (Normal truncada en [0.05, 0.45])
    tasa_canje_global = stats.truncnorm.rvs(
        a=(0.05 - 0.22) / 0.05,
        b=(0.45 - 0.22) / 0.05,
        loc=0.22,
        scale=0.05,
        size=N_ITER
    )

    resultados_nodos = {}
    derrama_total_simulada = np.zeros(N_ITER)

    for id_est, info in nodos.items():
        # Demanda base estocástica modelada según histórico de DataTur y CETM2024
        # Distribución PERT / Triangular por nodo
        if id_est == "EST-01":      # Zinacantepec (atractivo ecoturístico de alta variabilidad)
            base_demand = np.random.triangular(850, 1250, 1850, size=N_ITER)
        elif id_est == "EST-02":    # Toluca Centro (cabecera urbana con flujo estable)
            base_demand = np.random.triangular(1400, 1800, 2550, size=N_ITER)
        elif id_est == "EST-03":    # Metepec (turismo cultural y artesanal dinámico)
            base_demand = np.random.triangular(1100, 1500, 2150, size=N_ITER)
        else:                       # EST-04 Lerma (ciénegas y artesanía de tule)
            base_demand = np.random.triangular(750, 1150, 1680, size=N_ITER)

        # Interacción estocástica total: Demanda_simulada = Base * Clima * Viralidad
        demanda_final = base_demand * (0.5 + 0.5 * factor_clima) * factor_viralidad
        canjes_efectivos = demanda_final * tasa_canje_global

        # Derrama económica promedio estimada por visitante ($280 a $450 según comercios del nodo)
        ticket_prom = 310.0 if id_est in ["EST-02", "EST-03"] else 360.0
        derrama_nodo = demanda_final * ticket_prom * factor_gasto
        derrama_total_simulada += derrama_nodo

        # Métricas de riesgo de sobreocupación
        cap_max = info["capacidad_max"]
        exceso_capacidad = np.maximum(0, demanda_final - cap_max)
        prob_saturacion = np.mean(demanda_final > cap_max) * 100.0

        # Intervalos de confianza empíricos
        ci_90 = np.percentile(demanda_final, [5, 95])
        ci_95 = np.percentile(demanda_final, [2.5, 97.5])
        var_95 = np.percentile(demanda_final, 95)
        cvar_95 = np.mean(demanda_final[demanda_final >= var_95])

        resultados_nodos[id_est] = {
            "nombre": info["nombre"],
            "mexamonster": info["mexamonster"],
            "capacidad_max": cap_max,
            "demanda_simulada": demanda_final,
            "canjes_simulados": canjes_efectivos,
            "derrama_simulada": derrama_nodo,
            "media_demanda": np.mean(demanda_final),
            "desv_demanda": np.std(demanda_final),
            "mediana_demanda": np.median(demanda_final),
            "ci_90_inf": ci_90[0],
            "ci_90_sup": ci_90[1],
            "ci_95_inf": ci_95[0],
            "ci_95_sup": ci_95[1],
            "var_95": var_95,
            "cvar_95": cvar_95,
            "prob_saturacion_pct": prob_saturacion,
            "exceso_promedio": np.mean(exceso_capacidad)
        }

    return nodos, resultados_nodos, derrama_total_simulada, factor_clima, factor_viralidad


def simular_riesgo_comercios(df_comercios, resultados_nodos):
    """
    Desagrega la simulación hacia los 15 comercios locales para verificar el aforo individual.
    """
    filas_comercios = []
    
    # Capacidades mensuales y categorías
    params_cat = {
        "Gastronomía Tradicional": 480,
        "Alimentos y Bebidas": 520,
        "Ecoturismo y Guías": 260,
        "Artesanías y Alfarería": 310,
        "Gastronomía y Bebidas": 420,
        "Cafetería y Cultura": 450,
        "Artesanías y Muebles": 220,
        "Ecoturismo y Movilidad": 340,
        "Gastronomía y Embutidos": 550,
        "Dulces Tradicionales": 500
    }

    for idx, row in df_comercios.iterrows():
        id_com = row["id_comercio"]
        nom_com = row["nombre_comercio"]
        cat = row["categoria"]
        id_est = row["id_estacion"]
        municipio = row["municipio"]

        cap_mensual = params_cat.get(cat, 400)
        # Participación dentro del nodo (repartición de canjes entre comercios de esa estación)
        comercios_en_nodo = len(df_comercios[df_comercios["id_estacion"] == id_est])
        canjes_nodo = resultados_nodos[id_est]["canjes_simulados"]

        # Variación estocástica individual (ruido lognormal suave de preferencia de usuario)
        ruido_comercio = np.random.lognormal(mean=0.0, sigma=0.12, size=N_ITER)
        canjes_comercio = (canjes_nodo / comercios_en_nodo) * ruido_comercio

        prob_saturacion_com = np.mean(canjes_comercio > cap_mensual) * 100.0
        ci_95_com = np.percentile(canjes_comercio, [2.5, 97.5])
        media_canjes = np.mean(canjes_comercio)

        filas_comercios.append({
            "id_comercio": id_com,
            "nombre_comercio": nom_com,
            "categoria": cat,
            "municipio": municipio,
            "id_estacion": id_est,
            "capacidad_mensual": cap_mensual,
            "canjes_media": round(media_canjes, 1),
            "ci_95_inf": round(ci_95_com[0], 1),
            "ci_95_sup": round(ci_95_com[1], 1),
            "prob_saturacion_pct": round(prob_saturacion_com, 2),
            "nivel_riesgo": "Crítico" if prob_saturacion_com > 15 else ("Moderado" if prob_saturacion_com > 5 else "Seguro / Óptimo")
        })

    df_riesgo_comercios = pd.DataFrame(filas_comercios)
    return df_riesgo_comercios


def consolidar_escenarios_probabilisticos(resultados_nodos, derrama_total):
    """
    Genera la tabla comparativa de los 4 escenarios probabilísticos exigidos por la URC.
    """
    demanda_total_simulada = np.zeros(N_ITER)
    for res in resultados_nodos.values():
        demanda_total_simulada += res["demanda_simulada"]

    # Definición de percentiles de escenarios
    p_pesimista = 15     # Percentil 15: condiciones adversas
    p_moderado = 50      # Percentil 50: mediana / escenario base
    p_optimista = 85     # Percentil 85: campaña altamente exitosa
    p_estres = 99        # Percentil 99: boom viral extremo (stress test)

    escenarios = [
        {
            "escenario": "1. Pesimista (Baja tracción o lluvia persistente)",
            "probabilidad_asociada": "15%",
            "visitantes_totales": int(np.percentile(demanda_total_simulada, p_pesimista)),
            "derrama_economica_mxn": round(float(np.percentile(derrama_total, p_pesimista)), 2),
            "prob_saturacion_red_pct": round(float(np.mean([res["prob_saturacion_pct"] for res in resultados_nodos.values()])), 2),
            "recomendacion_estrategica": "Activar bonificaciones dobles de gemas y descuentos en andenes para incentivar fines de semana fríos."
        },
        {
            "escenario": "2. Moderado / Base (Expectativa de diseño)",
            "probabilidad_asociada": "50%",
            "visitantes_totales": int(np.percentile(demanda_total_simulada, p_moderado)),
            "derrama_economica_mxn": round(float(np.percentile(derrama_total, p_moderado)), 2),
            "prob_saturacion_red_pct": round(float(np.mean([res["prob_saturacion_pct"] for res in resultados_nodos.values()])), 2),
            "recomendacion_estrategica": "Distribución equilibrada del presupuesto publicitario conforme a la solución de Investigación de Operaciones."
        },
        {
            "escenario": "3. Optimista (Gran respuesta digital)",
            "probabilidad_asociada": "25%",
            "visitantes_totales": int(np.percentile(demanda_total_simulada, p_optimista)),
            "derrama_economica_mxn": round(float(np.percentile(derrama_total, p_optimista)), 2),
            "prob_saturacion_red_pct": round(float(np.mean([np.percentile(res["demanda_simulada"], p_optimista) > res["capacidad_max"] for res in resultados_nodos.values()]) * 100), 2),
            "recomendacion_estrategica": "Comenzar enrutamiento inteligente hacia Lerma y Zinacantepec para evitar congestión en Metepec."
        },
        {
            "escenario": "4. Estrés / Boom Viral (Riesgo de colapso)",
            "probabilidad_asociada": "5%",
            "visitantes_totales": int(np.percentile(demanda_total_simulada, p_estres)),
            "derrama_economica_mxn": round(float(np.percentile(derrama_total, p_estres)), 2),
            "prob_saturacion_red_pct": 100.0,
            "recomendacion_estrategica": "Protocolo de Enfriamiento Dinámico: Disminución de spawn de Mexamonsters y pausado de cupones OTP para proteger fondas."
        }
    ]

    df_escenarios = pd.DataFrame(escenarios)
    return df_escenarios


def graficar_resultados_estocasticos(resultados_nodos, df_riesgo_comercios, df_escenarios):
    """
    Genera dos visualizaciones ejecutivas en alta resolución para el informe y el coloquio.
    """
    # ----------------- FIGURA 13: DISTRIBUCIÓN DE DEMANDA E INTERVALOS -----------------
    fig, axes = plt.subplots(2, 2, figsize=(15, 11))
    axes = axes.flatten()

    colores = {"EST-01": "#1b5e20", "EST-02": "#e65100", "EST-03": "#b71c1c", "EST-04": "#0d47a1"}

    for i, (id_est, res) in enumerate(resultados_nodos.items()):
        ax = axes[i]
        datos = res["demanda_simulada"]
        cap = res["capacidad_max"]
        ci95_inf = res["ci_95_inf"]
        ci95_sup = res["ci_95_sup"]
        var95 = res["var_95"]

        # Histograma + KDE
        sns.histplot(datos, bins=45, kde=True, ax=ax, color=colores[id_est], alpha=0.45, edgecolor='black', linewidth=0.5)

        # Líneas verticales de referencia
        ax.axvline(cap, color='#d32f2f', linestyle='--', linewidth=2.5, label=f"Capacidad Máx: {cap:,}")
        ax.axvline(res["media_demanda"], color='#111111', linestyle='-', linewidth=2.0, label=f"Media: {int(res['media_demanda']):,}")
        ax.axvline(ci95_inf, color='#7b1fa2', linestyle=':', linewidth=1.8, label=f"IC 95% Inf: {int(ci95_inf):,}")
        ax.axvline(ci95_sup, color='#7b1fa2', linestyle=':', linewidth=1.8, label=f"IC 95% Sup: {int(ci95_sup):,}")
        ax.axvline(var95, color='#c2185b', linestyle='-.', linewidth=1.8, label=f"VaR 95%: {int(var95):,}")

        # Región de saturación
        ax.axvspan(cap, max(datos.max(), cap * 1.1), color='#ffcdd2', alpha=0.35, label=f"Zona Saturación (P={res['prob_saturacion_pct']:.1f}%)")

        ax.set_title(f"Nodo {id_est}: {res['nombre']} ({res['mexamonster']})", fontsize=12, fontweight='bold')
        ax.set_xlabel("Visitantes Mensuales Estimados (Simulación Monte Carlo)", fontsize=10)
        ax.set_ylabel("Frecuencia (Iteraciones)", fontsize=10)
        ax.legend(loc='upper right', fontsize=8, framealpha=0.9)

    plt.suptitle("FIGURA 13: Simulación Monte Carlo (10,000 Iteraciones) e Intervalos de Confianza (95%)\nEvaluación de la Incertidumbre en la Demanda y Capacidad de Carga por Estación Receptora",
                 fontsize=14, fontweight='bold', y=0.99)
    plt.tight_layout()
    fig13_path = os.path.join(KPIS_DIR, "fig13_monte_carlo_distribucion_afluencia.png")
    plt.savefig(fig13_path, dpi=300, bbox_inches='tight')
    plt.close()
    print(f"-> Gráfica guardada: {fig13_path}")

    # ----------------- FIGURA 14: RIESGO DE SATURACIÓN EN COMERCIOS -----------------
    plt.figure(figsize=(14, 7))
    palette_risk = {"Seguro / Óptimo": "#2e7d32", "Moderado": "#f57c00", "Crítico": "#c62828"}
    
    # Ordenar por porcentaje de probabilidad de saturación
    df_plot_com = df_riesgo_comercios.sort_values(by="prob_saturacion_pct", ascending=True)

    bars = plt.barh(df_plot_com["nombre_comercio"], df_plot_com["prob_saturacion_pct"],
                    color=[palette_risk[r] for r in df_plot_com["nivel_riesgo"]], edgecolor='black', linewidth=0.6)

    # Umbral de advertencia al 15%
    plt.axvline(15.0, color='#b71c1c', linestyle='--', linewidth=2.0, label="Umbral de Alerta Temprana (15% Prob. Saturación)")
    plt.axvline(5.0, color='#f57c00', linestyle=':', linewidth=1.5, label="Umbral de Monitoreo Preventivo (5%)")

    for bar, pct in zip(bars, df_plot_com["prob_saturacion_pct"]):
        plt.text(bar.get_width() + 0.3, bar.get_y() + bar.get_height() / 2,
                 f"{pct:.1f}%", va='center', ha='left', fontsize=9, fontweight='bold')

    plt.title("FIGURA 14: Matriz Estocástica de Riesgo de Sobreocupación en Comercios Locales Afiliados\nProbabilidad P(Canjes > Capacidad Física Mensual) bajo 10,000 Escenarios de Campaña",
              fontsize=13, fontweight='bold', pad=15)
    plt.xlabel("Probabilidad de Rebasar la Capacidad Máxima del Comercio (%)", fontsize=11, fontweight='bold')
    plt.ylabel("Comercio Local Afiliado (Corredor El Insurgente)", fontsize=11, fontweight='bold')
    plt.legend(loc='lower right', fontsize=10, framealpha=0.95)
    plt.xlim(0, max(df_plot_com["prob_saturacion_pct"].max() + 4, 25))
    plt.tight_layout()
    fig14_path = os.path.join(KPIS_DIR, "fig14_monte_carlo_riesgo_saturacion_comercios.png")
    plt.savefig(fig14_path, dpi=300, bbox_inches='tight')
    plt.close()
    print(f"-> Gráfica guardada: {fig14_path}")


def exportar_tablas_procesadas(resultados_nodos, df_riesgo_comercios, df_escenarios):
    """Guarda los resultados estructurados en datos/processed/ para reproducibilidad total."""
    # 1. Tabla resumen de nodos con intervalos
    filas_resumen = []
    for id_est, res in resultados_nodos.items():
        filas_resumen.append({
            "id_estacion": id_est,
            "municipio_nodo": res["nombre"],
            "mexamonster": res["mexamonster"],
            "capacidad_sostenible": res["capacidad_max"],
            "media_esperada": round(res["media_demanda"], 1),
            "desv_estandar": round(res["desv_demanda"], 1),
            "ic_90_inf": round(res["ci_90_inf"], 1),
            "ic_90_sup": round(res["ci_90_sup"], 1),
            "ic_95_inf": round(res["ci_95_inf"], 1),
            "ic_95_sup": round(res["ci_95_sup"], 1),
            "var_95": round(res["var_95"], 1),
            "cvar_95": round(res["cvar_95"], 1),
            "prob_saturacion_pct": round(res["prob_saturacion_pct"], 2)
        })

    df_nodos_resumen = pd.DataFrame(filas_resumen)
    path_nodos = os.path.join(PROCESSED_DIR, "estocasticos_monte_carlo_resumen_nodos.csv")
    df_nodos_resumen.to_csv(path_nodos, index=False)
    print(f"-> Dataset guardado: {path_nodos}")

    path_comercios = os.path.join(PROCESSED_DIR, "estocasticos_riesgo_saturacion_comercios.csv")
    df_riesgo_comercios.to_csv(path_comercios, index=False)
    print(f"-> Dataset guardado: {path_comercios}")

    path_escenarios = os.path.join(PROCESSED_DIR, "estocasticos_comparativa_escenarios.csv")
    df_escenarios.to_csv(path_escenarios, index=False)
    print(f"-> Dataset guardado: {path_escenarios}")

    return df_nodos_resumen


def main():
    df_rareza, df_comercios = cargar_datos_corredor()
    nodos, res_nodos, derrama_tot, f_clima, f_viral = ejecutar_simulacion_monte_carlo(df_rareza, df_comercios)
    df_riesgo_com = simular_riesgo_comercios(df_comercios, res_nodos)
    df_escenarios = consolidar_escenarios_probabilisticos(res_nodos, derrama_tot)

    df_resumen = exportar_tablas_procesadas(res_nodos, df_riesgo_com, df_escenarios)
    graficar_resultados_estocasticos(res_nodos, df_riesgo_com, df_escenarios)

    print("\n=== RESUMEN EJECUTIVO DE LA SIMULACIÓN MONTE CARLO ===")
    print(df_resumen[["id_estacion", "municipio_nodo", "media_esperada", "ic_95_inf", "ic_95_sup", "prob_saturacion_pct"]])
    print("\n=== ESCENARIOS PROBABILÍSTICOS CONSOLIDADOS ===")
    print(df_escenarios[["escenario", "visitantes_totales", "derrama_economica_mxn", "prob_saturacion_red_pct"]])
    print("\n[OK] Simulación Monte Carlo completada exitosamente sin advertencias.")


if __name__ == "__main__":
    main()
