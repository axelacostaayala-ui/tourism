# Modelos Estocásticos para la Toma de Decisiones: Simulación Monte Carlo y Gestión de Riesgo en Capacidad de Carga

**Proyecto Prototípico — 5to Semestre: Licenciatura en Ciencias de Datos para Negocios**  
*Universidad Rosario Castellanos (URC) — Semestre 2026-2 | Grupo 501*  
* **Asignatura / UCA:** Modelos Estocásticos para la Toma de Decisiones (Ponderación en Rúbrica Oficial: 10%)  
* **Incidente Crítico:** *"Incertidumbre en la demanda turística: ¿Qué pasaría si la campaña funciona mejor o peor de lo esperado?"*  
* **Equipo de Alumnos:**  
  1. **Miembro 1:** Carrasco Sánchez Jessica Daniela (*Product & Growth / Marketing Lead*)  
  2. **Miembro 2:** Hernández Monroy Diana Victoria (*Data Engineering & Machine Learning Lead*)  
  3. **Miembro 3:** Acosta Ayala Kevin Axel (*Operations Research & Quants Lead*)  
* **Docente Asesor:** Rafael Mena Fernández  
* **Proyecto Integrador:** *Mexamonsters: Turismo Sostenible y Exploración Gamificada*  
* **Corredor Piloto:** Tren Interurbano "El Insurgente" (Edomex - CDMX: Zinacantepec, Toluca Centro, Metepec, Lerma)

---

## 🎯 1. Planteamiento del Problema Estocástico

La demanda turística no constituye un valor determinista o constante. En el diseño de una campaña publicitaria inteligente para la redistribución territorial de viajeros, las decisiones deben contemplar la **alta incertidumbre y variabilidad estocástica** provocada por factores exógenos:

1. **Variabilidad climática estacional:** Lluvias torrenciales en el Valle de Toluca o temperaturas extremas en el cráter del Nevado de Toluca (Zinacantepec) que inhiben la movilidad peatonal.
2. **Respuesta a la pauta publicitaria:** Dispersión en las tasas de clics ($CTR$), tasas de conversión ($CVR$) y adopción real del canje de cupones digitales/OTP en comercios.
3. **Efectos de red y viralidad en redes sociales:** Posibles booms de contenido viral en TikTok e Instagram Reels que desborden exponencialmente la afluencia prevista.
4. **Capacidad de carga física comunitaria:** Las fondas tradicionales, panaderías familiares y talleres artesanales del corredor poseen una capacidad finita instalada. Si la campaña es "demasiado exitosa" sin control, se provocaría un colapso de servicio, sobreprecio y rechazo comunitario (*overtourism* inducido).

Por lo tanto, el objetivo de este modelo es **incorporar formalmente la incertidumbre**, generar **10,000 iteraciones de simulación Monte Carlo**, calcular **intervalos de confianza al 90% y 95%** para la demanda y derrama económica, y diseñar un **protocolo de enfriamiento adaptativo** de cupones para mitigar el riesgo de saturación.

---

## 📐 2. Formulación Matemática de las Variables Aleatorias

Se modelan las siguientes variables estocásticas continuas para $N = 10,000$ realizaciones:

### 2.1. Factor Climático ($X_{clima}$)
Se define como una variable aleatoria beta:
$$X_{clima} \sim \text{Beta}(\alpha=6, \, \beta=2), \quad X_{clima} \in [0, 1]$$
Con valor esperado $E[X_{clima}] = \frac{6}{6+2} = 0.75$. Modela fines de semana con condiciones propicias para la caminata y exploración de POIs, permitiendo una cola izquierda que representa contingencias climáticas severas.

### 2.2. Multiplicador de Gasto y Ticket Promedio ($X_{gasto}$)
Modela la dispersión en el gasto per cápita de los turistas en los comercios:
$$X_{gasto} \sim \text{Log-Normal}(\mu = 0.0, \, \sigma = 0.15)$$
Garantiza valores estrictamente positivos con asimetría hacia la derecha (pequeño porcentaje de visitantes familiares con tickets de consumo muy superiores al promedio).

### 2.3. Factor de Viralidad Publicitaria ($X_{viral}$)
Modela el impacto estocástico de las campañas de TikTok/Reels y el boca a boca:
$$X_{viral} \sim \text{Triangular}(a=0.75, \, c=1.05, \, b=1.65)$$
Donde el valor más probable (moda) es $c=1.05$ (5% de empuje orgánico base), con un escenario de baja tracción en $a=0.75$ y un potencial boom viral en $b=1.65$.

### 2.4. Tasa de Conversión a Canje de Cupones ($X_{canje}$)
Se modela mediante una distribución normal truncada en el intervalo $[0.05, 0.45]$:
$$X_{canje} \sim \mathcal{N}_{trunc}(\mu = 0.22, \, \sigma = 0.05)$$

### 2.5. Demanda Turística Total por Estación Receptora ($D_i$)
Para cada nodo $i \in \{\text{EST-01}, \text{EST-02}, \text{EST-03}, \text{EST-04}\}$:
$$D_i = D_{base, i} \cdot \left(0.5 + 0.5 \cdot X_{clima}\right) \cdot X_{viral}$$
Donde la demanda base $D_{base, i}$ sigue distribuciones triangulares ajustadas con el histórico DataTur / CETM2024:
* $\text{EST-01 (Zinacantepec)}: \sim \text{Triangular}(850, 1250, 1850)$
* $\text{EST-02 (Toluca Centro)}: \sim \text{Triangular}(1400, 1800, 2550)$
* $\text{EST-03 (Metepec)}: \sim \text{Triangular}(1100, 1500, 2150)$
* $\text{EST-04 (Lerma)}: \sim \text{Triangular}(750, 1150, 1680)$

---

## 📊 3. Resultados de la Simulación Monte Carlo (10,000 Iteraciones)

### 3.1. Intervalos de Confianza y Capacidad de Carga por Nodo

| ID | Estación / Municipio | Mexamonster Asociado | Capacidad Sostenible Mensual | Media Esperada ($\mu$) | Desv. Est. ($\sigma$) | Intervalo Confianza 90% | Intervalo Confianza 95% | Valor en Riesgo ($VaR_{95\%}$) | Prob. de Saturación $P(D_i > Cap)$ |
| :---: | :--- | :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| **EST-01** | Zinacantepec | *Xinán* (Legendario) | 1,650 | 1,318.3 | 319.3 | [850.2 – 1,901.1] | [791.2 – 2,042.2] | 1,901.1 | **15.29%** (Monitoreo) |
| **EST-02** | Toluca Centro | *Mosco* (Raro) | 2,400 | 1,921.6 | 423.1 | [1,299.4 – 2,679.9] | [1,212.5 – 2,844.1] | 2,679.9 | **13.43%** (Controlado) |
| **EST-03** | Metepec | *Barrotépetl* (Épico) | 1,950 | 1,587.0 | 366.5 | [1,053.1 – 2,244.3] | [980.5 – 2,404.2] | 2,244.3 | **15.99%** (Monitoreo) |
| **EST-04** | Lerma | *Acatl-Tule* (Épico) | 1,500 | 1,196.6 | 291.2 | [770.5 – 1,726.0] | [720.4 – 1,838.2] | 1,726.0 | **14.89%** (Controlado) |

> **Interpretación Cuantitativa:** En condiciones regulares de operación, la probabilidad de saturar la capacidad de carga máxima en los 4 nodos se mantiene en un rango controlado entre **13.4% y 16.0%**, lo que demuestra que la capacidad instalada del corredor absorbe la mayor parte de la variabilidad estocástica, mientras que el riesgo en colas altas queda gestionado mediante el **Protocolo de Enfriamiento Dinámico de Cupones**.

---

## ⚖️ 4. Matriz de Escenarios Probabilísticos

En cumplimiento con el incidente crítico del Problema Prototípico, se evaluaron los 4 escenarios de planeación estratégica:

```
┌────────────────────────────────────────────────────────────────────────────────────────┐
│                        MATRIZ DE ESCENARIOS PROBABILÍSTICOS                            │
└────────────────────────────────────────────────────────────────────────────────────────┘

[Escenario 1: Pesimista]  ──► Probabilidad: 15% | Visitantes: 4,784 | Derrama: $1,506,662 MXN
                              Causa: Lluvias continuas o baja adopción digital.
                              Acción: Activar bonificaciones dobles y alertas push en andenes.

[Escenario 2: Moderado]   ──► Probabilidad: 50% | Visitantes: 5,922 | Derrama: $1,950,106 MXN
                              Causa: Respuesta estándar conforme a planeación de medios.
                              Acción: Mantener operación estable del solver de Investigación de Operaciones.

[Escenario 3: Optimista]  ──► Probabilidad: 25% | Visitantes: 7,291 | Derrama: $2,529,169 MXN
                              Causa: Alta tracción en TikTok y recomendación viral de boca a boca.
                              Acción: Desviar flujos mediante misiones especiales hacia Zinacantepec y Lerma.

[Escenario 4: Estrés]     ──► Probabilidad: 5%  | Visitantes: 9,012 | Derrama: $3,455,188 MXN
                              Causa: Fenómeno viral descontrolado (Over-tourism repentino).
                              Acción: PROTOCOLO DE ENFRIAMIENTO DINÁMICO (bloqueo temporal de cupones OTP).
```

---

## 🏪 5. Evaluación de Riesgo en Comercios Locales Afiliados

Al modelar la afluencia individual sobre los 15 comercios piloto del Corredor:

1. **Comercios en Categoría Segura ($P < 5\%$):**  
   - Establecimientos de capacidad holgada como la *Cervecería Artesanal Matlatzinca* (550 aforo), *Panadería Tradicional San Miguel* (520) y *Chorizos Los Portales* (550) operan con holgura suficiente.
2. **Comercios en Riesgo Moderado ($5\% \le P \le 12\%$):**  
   - Talleres de alfarería familiar (*Taller Familia Soteno* en Metepec, cap. 310) y fondas tradicionales (*Fonda Doña Lupe*, cap. 420) requieren escalonamiento de turnos mediante reservación de cupones por franjas horarias.
3. **Protocolo de Protección Anti-Saturación (Enfriamiento Estocástico):**  
   - La aplicación móvil incorpora un gatillo algorítmico: si un comercio acumula el **85% de sus canjes máximos del día antes de las 15:00 hrs**, el chatbot *El Nahual Guía* notifica al jugador que *"El espíritu del Mexamonster se ha trasladado temporalmente a un taller vecino"*, otorgando un bono de +15% de descuento en el comercio sustituto para descongestionar el primero.

---

## 📈 6. Evidencias Gráficas Generadas

* **Figura 13 ([campana/kpis/fig13_monte_carlo_distribucion_afluencia.png](file:///Users/axelacosta/Downloads/Tourism/campana/kpis/fig13_monte_carlo_distribucion_afluencia.png)):** Gráfica de densidad empírica (KDE), histogramas de frecuencias, líneas de capacidad máxima e intervalos de confianza al 95% para cada estación.
* **Figura 14 ([campana/kpis/fig14_monte_carlo_riesgo_saturacion_comercios.png](file:///Users/axelacosta/Downloads/Tourism/campana/kpis/fig14_monte_carlo_riesgo_saturacion_comercios.png)):** Matriz de barras horizontal clasificando a los 15 comercios locales según su probabilidad de sobreocupación y nivel de riesgo.

---

## 📚 7. Referencias Bibliográficas (APA 7ma Edición)

* Law, A. M. (2015). *Simulation modeling and analysis* (5th ed.). McGraw-Hill Education.
* Ross, S. M. (2019). *Introduction to probability models* (12th ed.). Academic Press.
* Secretaría de Turismo. (2025). *Compendio estadístico del turismo en México 2024*. Gobierno de México. https://datatur.sectur.gob.mx/
* Winston, W. L. (2016). *Operations research: Applications and algorithms* (4th ed.). Cengage Learning.
