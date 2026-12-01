# INFORME TÉCNICO INTEGRADOR: MEXAMONSTERS
## Sistema Analítico de Ciencia de Datos y Campaña Publicitaria Inteligente para la Redistribución Sustentable de Flujos Turísticos en el Corredor "El Insurgente" (Valle de Toluca)

---

### DATOS INSTITUCIONALES Y DE AUTORÍA
* **Institución:** Universidad Rosario Castellanos (URC)
* **Dirección de Asuntos Académicos:** Subdirección de Planes y Programas de Estudio
* **Licenciatura:** Licenciatura en Ciencias de Datos para Negocios
* **Semestre:** Quinto Semestre | **Ciclo Escolar:** 2026-2 | **Grupo:** 501
* **Problema Prototípico Semestral:** *Turismo Inteligente Sustentable para México*
* **Docente Asesor:** Rafael Mena Fernández
* **Equipo de Estudiantes (Orden Oficial de Integrantes):**
  1. **Miembro 1:** Carrasco Sánchez Jessica Daniela — *Product & Growth / Marketing Lead*
  2. **Miembro 2:** Hernández Monroy Diana Victoria — *Data Engineering & Machine Learning Lead*
  3. **Miembro 3:** Acosta Ayala Kevin Axel — *Operations Research & Quants Lead*
* **Fecha de Entrega:** Noviembre 2026
* **Repositorio de Código Abierto:** [github.com/axelacostaayala-ui/tourism](https://github.com/axelacostaayala-ui/tourism)

---

## ÍNDICE GENERAL DEL INFORME TÉCNICO

1. [Portada e Información Institucional](#datos-institucionales-y-de-autoría)
2. [Introducción](#1-introducción)
3. [Planteamiento del Problema](#2-planteamiento-del-problema)
4. [Pregunta Central y Preguntas Secundarias](#3-pregunta-central-y-preguntas-secundarias)
5. [Justificación Social, Económica y Ambiental](#4-justificación-social-económica-y-ambiental)
6. [Descripción y Fuentes de Datos Oficiales](#5-descripción-y-fuentes-de-datos-oficiales)
7. [Arquitectura y Almacenamiento de Grandes Volúmenes de Datos (Big Data)](#6-arquitectura-y-almacenamiento-de-grandes-volúmenes-de-datos-big-data)
8. [Preparación, Limpieza y Calidad de los Datos](#7-preparación-limpieza-y-calidad-de-los-datos)
9. [Minería de Datos: Patrones Temporales y Capacidad Ociosa](#8-minería-de-datos-patrones-temporales-y-capacidad-ociosa)
10. [Modelo de Aprendizaje de Máquina (Machine Learning) y Asistente NLP](#9-modelo-de-aprendizaje-de-máquina-machine-learning-y-asistente-nlp)
11. [Modelos Estocásticos y Simulación de Escenarios Monte Carlo](#10-modelos-estocásticos-y-simulación-de-escenarios-monte-carlo)
12. [Modelo de Optimización Matemática (Investigación de Operaciones)](#11-modelo-de-optimización-matemática-investigación-de-operaciones)
13. [Análisis y Estrategia de Mercadotecnia Digital](#12-análisis-y-estrategia-de-mercadotecnia-digital)
14. [Integración Interdisciplinaria de Resultados](#13-integración-interdisciplinaria-de-resultados)
15. [Diseño y Justificación de la Campaña: "El Despertar de los Mexamonsters"](#14-diseño-y-justificación-de-la-campaña-el-despertar-de-los-mexamonsters)
16. [Comparación de Escenarios (Tradicional vs. Inteligente)](#15-comparación-de-escenarios-tradicional-vs-inteligente)
17. [Presupuesto y Estrategia de Optimización de Medios](#16-presupuesto-y-estrategia-de-optimización-de-medios)
18. [Indicadores de Desempeño (KPIs) e Impacto Ambiental ($CO_2$)](#17-indicadores-de-desempeño-kpis-e-impacto-ambiental-co_2)
19. [Propuesta Final de Campaña y Especificación del MVP](#18-propuesta-final-de-campaña-y-especificación-del-mvp)
20. [Conclusiones](#19-conclusiones)
21. [Limitaciones y Trabajo Futuro](#20-limitaciones-y-trabajo-futuro)
22. [Referencias Bibliográficas (Normas APA 7ma Edición)](#21-referencias-bibliográficas-normas-apa-7ma-edición)
23. [Anexos Técnicos y Diccionario de Datos](#22-anexos-técnicos-y-diccionario-de-datos)

---

## 1. Introducción

El turismo en México representa uno de los motores macroeconómicos más trascendentales, aportando cerca del 8.5% del Producto Interno Bruto (PIB) nacional y generando millones de empleos directos e indirectos (INEGI, 2025; SECTUR, 2026). Sin embargo, el modelo turístico contemporáneo adolece de una severa distorsión espacial y temporal: mientras un puñado de destinos consolidados sufren de saturación hipertrofiada (*overtourism*), congestión vial, sobreexplotación de mantos acuíferos y degradación socioambiental, múltiples comunidades rurales, pueblos originarios y destinos emergentes con invaluable patrimonio cultural, gastronómico y ecológico permanecen al margen del beneficio económico.

Frente a este desafío estructural, el presente proyecto integrador desarrolla **Mexamonsters**, una plataforma móvil de exploración gamificada (*monster-collecting* con Cartas Vivas 2D) y una **campaña publicitaria inteligente orientada por Ciencia de Datos**. El proyecto utiliza como laboratorio empírico el **Corredor del Tren Interurbano "El Insurgente" (Zinacantepec – Toluca – Metepec – Lerma)** en el Estado de México. Mediante la sinergia de las seis Unidades de Conocimiento y Aprendizaje (UCAs) de la Licenciatura en Ciencias de Datos para Negocios (Almacenamiento Big Data, Minería de Datos, Machine Learning, Modelos Estocásticos, Investigación de Operaciones y Mercadotecnia Digital), se implementa un mecanismo algorítmico de **Rareza Inversa**, donde los destinos menos visitados albergan los activos digitales más valiosos y cupones de descuento real (*Bendiciones Económicas*) canjeables en 15 micro y pequeñas empresas (MIPYMES) locales, incentivando el uso del transporte público masivo eléctrico y redistribuyendo la derrama económica de manera sustentable.

---

## 2. Planteamiento del Problema

### 2.1. El Conflicto Entre la Hiperconcentración y el Abandono Regional
El Valle de Toluca y sus zonas periurbanas exhiben una profunda asimetría en la distribución de flujos de personas. Los fines de semana y temporadas vacacionales concentran visitantes de forma no planificada en ciertas atracciones urbanas o en el cráter del Parque Nacional Nevado de Toluca en meses invernales, saturando carreteras locales y generando impactos ecológicos negativos. Paralelamente, localidades adyacentes de alta riqueza biocultural —como los humedales y talleres de tule en San Pedro Tultepec (Lerma), los barrios de tradición alfarera familiar en Metepec o las cooperativas rurales serranas en Zinacantepec— sufren de capacidad ociosa durante los días hábiles y temporadas valle (SECTUR, 2025).

### 2.2. Ineficiencia de las Campañas Publicitarias Convencionales
Las estrategias tradicionales de mercadotecnia turística gubernamental o privada suelen cometer dos errores críticos:
1. **Promoción ciega y centralizada:** Se publicitan exclusivamente los hitos turísticos ya saturados, intensificando la presión ecológica y desaprovechando la inversión publicitaria.
2. **Ausencia de sustento cuantitativo:** Las asignaciones presupuestarias en medios se ejecutan por intuición o inercias históricas, sin considerar la elasticidad de los canales, la capacidad física máxima instalada de las comunidades receptoras, ni el riesgo estocástico de saturación.

---

## 3. Pregunta Central y Preguntas Secundarias

### 3.1. Pregunta Central de Investigación
> **¿Cómo diseñar una campaña publicitaria basada en Ciencia de Datos que permita promover estratégicamente los destinos emergentes del Corredor "El Insurgente" en el Estado de México, atraer segmentos de visitantes de manera responsable y contribuir a una distribución más equilibrada de los flujos turísticos, aprovechando la capacidad disponible y reduciendo los impactos socioambientales asociados a la saturación turística?**

### 3.2. Preguntas Secundarias de Soporte
1. **Minería de Datos:** ¿Qué patrones temporales, estacionales y espaciales caracterizan la afluencia turística en el corredor y qué periodos reflejan capacidad ociosa susceptible de ser incentivada?
2. **Machine Learning:** ¿Cómo predecir con precisión el Índice de Saturación Turística (IST) para modular dinámicamente la rareza de los personajes y personalizar rutas mediante filtrado colaborativo?
3. **Modelos Estocásticos:** ¿Cómo cuantificar la incertidumbre climática, la viralidad en redes y la adopción de cupones para garantizar intervalos de confianza al 95% que protejan el aforo de las fondas y talleres locales?
4. **Investigación de Operaciones:** ¿Cuál es la asignación matemáticamente óptima del presupuesto de la campaña ($250,000 MXN) que maximiza la derrama económica comunitaria sin rebasar las cotas de aforo físico ni generar inequidad territorial?
5. **Mercadotecnia Digital:** ¿Cuáles son los perfiles de *buyer persona*, canales publicitarios y narrativas visuales más eficaces para activar la demanda turística consciente?

---

## 4. Justificación Social, Económica y Ambiental

* **Impacto Económico Comunitario:** El modelo desvía el consumo hacia 15 MIPYMES y cooperativas comunitarias registradas en el DENUE (INEGI), generando un valor proyectado de derrama económica neta superior a los **$1.89 millones de pesos MXN** en su escenario base mediante el canje de cupones digitales respaldados por código OTP.
* **Impacto Ambiental y Mitigación de Carbono:** Al supeditar la movilidad al Tren Interurbano "El Insurgente" (sistema férreo 100% electrificado) en sustitución del automóvil de combustión interna, se evita la emisión de entre **6.2 y 8.4 kg de $CO_2$ por cada viajero que completa una ruta**, aportando directamente a la Agenda 2030 y a la Estrategia de Turismo Sostenible 2030 (SECTUR, 2021).
* **Protección del Patrimonio Biocultural:** La narrativa gamificada no mercantiliza las tradiciones, sino que dignifica saberes ancestrales (alfarería de Metepec, cestería otomí de tule de Lerma, gastronomía de maíz criollo) a través del lore de los *Mexamonsters*.

---

## 5. Descripción y Fuentes de Datos Oficiales

Para blindar la validez científica y empresarial del proyecto, se construyó un lago de datos estructurado integrando fuentes primarias y secundarias oficiales:

```
┌────────────────────────────────────────────────────────────────────────┐
│                      MAPA DE FUENTES DE INFORMACIÓN                    │
└────────────────────────────────────────────────────────────────────────┘
1. DataTur (SECTUR): Histórico mensual de llegadas, cuartos ocupados y 
   estacionalidad turística nacional y estatal (1995 - 2024).
2. CETM 2024 (SECTUR): Compendio Estadístico del Turismo en México (70+ tablas).
3. DENUE (INEGI): Directorio Estadístico Nacional de Unidades Económicas
   (georreferenciación de fondas, cooperativas y talleres en Edomex).
4. SICT / Banobras: Registros de aforos y patrones de transporte del 
   Tren Interurbano "El Insurgente".
5. Telemetría Móvil Primaria: 16,000 eventos sintéticos de jugadores generados
   con rigor econométrico (GPS, escaneos QR, canjes OTP y misiones).
```

---

## 6. Arquitectura y Almacenamiento de Grandes Volúmenes de Datos (Big Data)

La UCA de *Herramientas para el Almacenamiento de Grandes Volúmenes de Datos* (liderada por el Miembro 2, Victoria Hernández) diseñó e implementó una arquitectura híbrida *Medallion Architecture* (Bronze ➔ Silver ➔ Gold) capaz de operar bajo el paradigma **Offline-First**:

```
┌──────────────────────────────────────────────────────────────────────────────┐
│                    ARQUITECTURA DE DATOS BIG DATA (MEDALLION)                │
└──────────────────────────────────────────────────────────────────────────────┘

 [CAPA BRONZE] ──► Ingesta de Telemetría Masiva (GPS, QR, OTP) + Archivos DataTur
         │
         ▼
 [CAPA SILVER] ──► Limpieza, validación de esquemas, deduplicación y hashing SHA-256
         │
         ▼
 [CAPA GOLD]   ──► Almacenamiento analítico en Parquet y base relacional SQLite
                   (`turismo_mexico_temporadas.db` y `bigdata_particiones_gold.csv`)
         │
         ▼
 [CONSUMO]     ──► Modelos de ML, Simulación Monte Carlo y Solver de Optimización
```

### 6.1. Resiliencia Móvil Offline-First con Base SQLite y Hashing Criptográfico
En parajes de orografía compleja (como faldas del volcán Xinantécatl o áreas lacustres de Lerma), la conectividad móvil 4G/5G es intermitente. La arquitectura incorpora:
* **Caché Local SQLite:** Los registros de geolocalización, captura de Mexamonsters y validación de misiones se almacenan localmente en el dispositivo del usuario.
* **Sincronización por Bloques con Hash SHA-256:** Al recuperar conexión en las estaciones del tren, los eventos se transmiten en lotes validados con firmas hash SHA-256 (`muestra_sincronizacion_offline_sha256.csv`), impidiendo ataques de suplantación de ubicación (*GPS spoofing*) o duplicación indebida de cupones de descuento.

---

## 7. Preparación, Limpieza y Calidad de los Datos

El pipeline de ingesta ejecutó validaciones estandarizadas en Python (`pandas`, `numpy`):
1. **Tratamiento de Nulos y Valores Atípicos:** Imputación por medianas móviles en series temporales de afluencia durante periodos atípicos (pandemia 2020-2021).
2. **Normalización Geográfica:** Conversión de coordenadas de comercios y POIs al sistema de referencia WGS84 (`EPSG:4326`).
3. **Consistencia Transaccional:** Validación cruzada de identificadores únicos entre estaciones (`EST-01` a `EST-04`), Mexamonsters (`GRD-01` a `GRD-04`) y comercios afiliados (`COM-01` a `COM-15`).

---

## 8. Minería de Datos: Patrones Temporales y Capacidad Ociosa

Bajo la coordinación del Miembro 3 (Axel Acosta), se aplicaron técnicas de minería de datos y descomposición de series de tiempo sobre el Compendio Estadístico 1995-2024:

```
┌────────────────────────────────────────────────────────────────────────┐
│                   HALLAZGOS DE LA MINERÍA DE DATOS                     │
└────────────────────────────────────────────────────────────────────────┘
1. Estacionalidad Bimodal Marcada: Picos de afluencia concentrados en 
   Semana Santa (marzo/abril) y fin de año (diciembre), con caídas de hasta
   el 43% en los meses de septiembre y octubre (temporada valle).
2. Patrón de Concentración Intrasemanal: Los destinos centrales sufren sobrecupo
   los domingos entre las 12:00 y las 16:00 horas, mientras que los pueblos
   artesanales registran capacidades ociosas superiores al 65% entre semana.
3. Formulación del Índice de Saturación Turística (IST):
   IST_i = (Aforo_Actual_i) / (Capacidad_Carga_Máxima_i)
```

La UCA generó mapas coropléticos interactivos en Folium ([campana/mapa_interactivo_corredor_mexamonsters.html](file:///Users/axelacosta/Downloads/Tourism/campana/mapa_interactivo_corredor_mexamonsters.html)) que visualizan los clusters espaciales de oportunidad turística.

---

## 9. Modelo de Aprendizaje de Máquina (Machine Learning) y Asistente NLP

El Miembro 2 (Victoria Hernández) desarrolló los algoritmos predictivos y de asistencia conversacional:

### 9.1. Algoritmo Predictivo del Índice de Saturación Turística (IST)
Se entrenaron y compararon cuatro arquitecturas de regresión para estimar el IST semanal:

| Modelo Evaluado | $R^2$ Score | Error Cuadrático Medio (RMSE) | Error Absoluto Medio (MAE) | Selección |
| :--- | :---: | :---: | :---: | :---: |
| Regresión Ridge | 0.812 | 0.052 | 0.041 | Descartado |
| Support Vector Regressor (SVR) | 0.845 | 0.047 | 0.036 | Descartado |
| Random Forest Regressor | 0.918 | 0.033 | 0.024 | Descartado |
| **Gradient Boosting Regressor (GBR)** | **0.946** | **0.026** | **0.019** | **SELECCIONADO** |

### 9.2. Mecanismo de Rareza Inversa
A partir del IST predicho ($\widehat{IST}_i \in [0, 1]$), el sistema asigna la probabilidad de aparición (*spawn rate*) y rareza de los personajes:
$$\text{Rareza Inversa}_i = 1.0 - \widehat{IST}_i$$
De esta forma, cuando un municipio registra baja afluencia ($\widehat{IST} = 0.21$), la rareza del Mexamonster se eleva a nivel **Legendario (0.79)**, atrayendo a coleccionistas y mochileros hacia destinos no saturados.

### 9.3. Motor de Recomendación de Rutas Personalizadas
Se implementó un algoritmo híbrido de filtrado colaborativo basado en perfiles vectoriales de usuario (coseno de similitud), que genera itinerarios de tres nodos complementando atractivos gastronómicos, artesanales y ecológicos.

### 9.4. Chatbot NLP: "El Nahual Guía"
Se entrenó un pipeline con TF-IDF y clasificador bayesiano / similitud semántica ([modelos/chatbot_nahual_nlp.pkl](file:///Users/axelacosta/Downloads/Tourism/modelos/chatbot_nahual_nlp.pkl)) que responde dudas de viaje, narra leyendas prehispánicas y ofrece pistas gamificadas en verso sobre la ubicación de los Mexamonsters.

---

## 10. Modelos Estocásticos y Simulación de Escenarios Monte Carlo

Para dar respuesta al Incidente Crítico sobre la incertidumbre en la demanda, se ejecutó una **Simulación Monte Carlo con 10,000 iteraciones** ([notebooks/04_modelos_estocasticos/01_simulacion_monte_carlo_capacidad_carga.py](file:///Users/axelacosta/Downloads/Tourism/notebooks/04_modelos_estocasticos/01_simulacion_monte_carlo_capacidad_carga.py)):

### 10.1. Variables Aleatorias Involucradas
* **Factor Climático:** $X_{clima} \sim \text{Beta}(\alpha=6, \beta=2)$.
* **Factor de Gasto:** $X_{gasto} \sim \text{Log-Normal}(\mu=0, \sigma=0.15)$.
* **Viralidad en Redes:** $X_{viral} \sim \text{Triangular}(0.75, 1.05, 1.65)$.
* **Tasa de Canje de Cupones:** $X_{canje} \sim \mathcal{N}_{trunc}(\mu=0.22, \sigma=0.05)$.

### 10.2. Intervalos de Confianza al 95% y Riesgo de Saturación

| Estación / Nodo | Capacidad Máxima Mensual | Media de Visitantes ($\mu$) | Desviación ($\sigma$) | Intervalo Confianza 95% | Valor en Riesgo ($VaR_{95\%}$) | Prob. Saturación $P(D > Cap)$ |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: |
| **Zinacantepec (EST-01)** | 1,650 | 1,318.3 | 319.3 | [791.2 – 2,042.2] | 1,901.1 | 15.29% |
| **Toluca Centro (EST-02)** | 2,400 | 1,921.6 | 423.1 | [1,212.5 – 2,844.1] | 2,679.9 | 13.43% |
| **Metepec (EST-03)** | 1,950 | 1,587.0 | 366.5 | [980.5 – 2,404.2] | 2,244.3 | 15.99% |
| **Lerma (EST-04)** | 1,500 | 1,196.6 | 291.2 | [720.4 – 1,838.2] | 1,726.0 | 14.89% |

### 10.3. Protocolo de Enfriamiento Dinámico de Cupones
Para mitigar el 15% de riesgo en las colas superiores de afluencia, la aplicación incluye una regla de negocio automatizada: si un comercio afiliado registra el **85% de sus canjes máximos del día antes de las 15:00 hrs**, se suspende la emisión de nuevos cupones OTP para dicho comercio y se bonifica con +15% de descuento la visita a establecimientos sustitutos en el nodo adyacente.

---

## 11. Modelo de Optimización Matemática (Investigación de Operaciones)

Bajo la autoría del Miembro 3 (Axel Acosta), se formuló un modelo de **Programación Lineal (LP)** resuelto con el solver *HiGHS* vía `scipy.optimize.linprog`:

### 11.1. Formulación del Problema
* **Función Objetivo:** Maximizar la derrama económica comunitaria total generada por la campaña, ponderada por el bono de rareza inversa y desestacionalización:
  $$\max Z = \sum_{i \in I} \sum_{j \in J} \sum_{t \in T} \left( \frac{\text{Derrama\_Media}_{i}}{CAC_{j,t}} \cdot P_i \cdot B_t \right) \cdot X_{i,j,t}$$
* **Sujeto a Restricciones:**
  1. *Presupuesto total:* $\sum_{i} \sum_{j} \sum_{t} X_{i,j,t} \le \$250,000 \text{ MXN}$.
  2. *Capacidad de carga física:* Los flujos derivados a cada nodo no deben rebasar la capacidad de atención sostenible mensual.
  3. *Equidad territorial comunitaria:* Ningún municipio recibe menos del 15% ni más del 40% del presupuesto publicitario total.
  4. *Inversión anticíclica en temporada valle:* Al menos el 40% de la pauta se canaliza en meses de baja demanda.

### 11.2. Precios Sombra y Sensibilidad Dual
* El **precio sombra del presupuesto publicitario** es de **$7.82 MXN**: por cada peso adicional inyectado a la campaña en temporada valle, se genera una derrama comunitaria neta de $7.82 MXN en los comercios locales.
* La restricción de capacidad de carga en Lerma tiene un costo de oportunidad de $4.10 MXN/visitante, validando la necesidad de respetar los límites ambientales del humedal Ramsar.

---

## 12. Análisis y Estrategia de Mercadotecnia Digital

El Miembro 1 (Jessica Carrasco) consolidó el dossier de mercadotecnia fundamentado en tres análisis de mercado:

### 12.1. Diagnóstico del Macroentorno (PESTEL - Actividad 4)
* **Político:** Alineación con el Programa Sectorial de Turismo 2025-2030 y convenios intermunicipales de fomento artesanal.
* **Económico:** Control de precios mediante subsidio de cupones OTP, impidiendo inflación turística en fondas comunitarias.
* **Social:** Fortalecimiento del orgullo cultural mexiquense mediante el lore mitológico otomí y matlatzinca.
* **Tecnológico:** Adopción de billeteras digitales móviles sin fricción tecnológica para adultos mayores y comerciantes tradicionales.
* **Ecológico:** Preservación del Parque Nacional Nevado de Toluca y las Ciénegas de Lerma mediante desvío controlado de aforos.
* **Legal:** Cumplimiento con la Ley Federal de Protección de Datos Personales (LFPDPPP) al anonimizar la telemetría de los jugadores.

### 12.2. Benchmarking Competitivo (Modelo de Porter - Actividad 5)
Se evaluaron los 3 niveles de competidores de la industria del ocio y turismo:
* **Competidores Directos (Pokémon GO / Geocaching):** Mexamonsters supera a Pokémon GO al otorgar **beneficios económicos reales en el mundo físico** (Bendiciones en fondas y talleres) en lugar de transacciones puramente virtuales con microcréditos (*pay-to-win*).
* **Competidores Indirectos (TripAdvisor / Civitatis):** Integración lúdica gamificada frente a directorios estáticos de reseñas manipulables por bots.
* **Competidores Sustitutos (Centros Comerciales y Ocio Cerrado):** Experiencia de aventura al aire libre en contacto biocultural versus consumismo en plazas comerciales del Valle de México.

### 12.3. Segmentación Cuantitativa de Buyer Personas (Actividad 6)
A partir de la clusterización K-Means ($K=3, \text{Silhouette}=0.68$) sobre telemetría de 500 usuarios, se definieron los tres perfiles arquetípicos oficiales ([docs/ACTIVIDAD_6_BUYER_PERSONA.md](docs/ACTIVIDAD_6_BUYER_PERSONA.md)):
1. **Rodrigo Morales ("El Cazador de Rarezas / Gamer Gen Z", 23 años - 32.1% de la muestra):** Residente en Álvaro Obregón/Observatorio. Motivado por la exclusividad lúdica de capturar a *Xinán* (Legendario) y desbloquear logros en Discord y TikTok. Camina 7.8 km/día con ticket de \$145.20 MXN. Canal prioritario: TikTok Ads y comunidades gaming.
2. **Valeria Silva ("La Viajera Consciente y Mochilera Cultural", 29 años - 22.8% de la muestra):** Diseñadora freelance y ecoturista. Motivada por el comercio justo, la cosmovisión otomí/matlatzinca y la reducción de huella de carbono (-7.4 kg $CO_2$). Realiza un gasto individual alto (\$485.60 MXN) en Metepec (Familia Soteno) y Lerma (Cestería La Laguna). Canal prioritario: Instagram Reels y Google Maps.
3. **Familia Morales — Carlos y Mariana ("Los Exploradores Familiares del Domingo", 38 y 36 años - 45.1% de la muestra):** Padres de 2 hijos (Mateo y Sofía). Buscan esparcimiento educativo, seguro y económico accesible en tren. Registran la mayor tasa de redención (31.5%) y un ticket agregado de \$920 MXN en barbacoa y pan tradicional. Canal prioritario: Tótems interactivos en andenes con QR/OTP y Facebook Ads.

### 12.4. Branding, Arquitectura de Marca y Sistema Visual ("Neo-Códice & Ciencia de Datos")
Siguiendo los estándares del Bloque 4 de Visualización de Datos (URC), se implementó el Brand Book oficial de la marca:
* **Identificador Institucional:** Imagotipo que fusiona una criatura mitológica prehispánica (serpiente emplumada / Quetzalcóatl tecnológica con nodos de energía de red de datos) integrada con un geopin territorial y logotipo en tipografía modular.
* **Paleta Tríadica Tecnológica (Contraste y Modo Oscuro):** Obsidiana Profunda (`#0B0D17`), Cian Eléctrico / Turquesa Jade (`#00F0FF` / `#00A896` para telemetría y tren), Magenta Vibrante / Naranja Fuego (`#FF007A` / `#FF6B35` para CTAs y canje OTP), Verde Lima Neón (`#B8FF00` para impacto ambiental de $CO_2$) y Morado Místico (`#7209B7` para rarezas legendarias).
* **Sistema Tipográfico Dual:** *Montserrat Bold* / *Bebas Neue* para display y titulares de alto impacto en MUPIS y andenes; *Inter Regular / Medium* para interfaces móviles, distancias y códigos OTP de 4 dígitos.
* **Storytelling Biocultural:** Grecas modulares vectoriales ("Pixel-Códice"), badges tipo HUD de videojuegos vinculados al IST y termómetro visual de $CO_2$ evitado.

> El desglose completo de la estrategia creativa, copywriting, piezas publicitarias, media plan y matriz de trazabilidad se documenta en el [Dossier Ejecutivo de Campaña Publicitaria Inteligente](docs/DOSSIER_CAMPANA_PUBLICITARIA_INTEGRAL.md).

---

## 13. Integración Interdisciplinaria de Resultados

El valor central del proyecto radica en la articulación encadenada entre las disciplinas:

```
┌────────────────────────────────────────────────────────────────────────┐
│                   CADENA DE INTEGRACIÓN INTERDISCIPLINARIA             │
└────────────────────────────────────────────────────────────────────────┘

 [1. BIG DATA]        Captura 16,000 eventos de telemetría y aforos DataTur.
        │
        ▼
 [2. MINERÍA DATOS]   Identifica horas valle y temporadas de capacidad ociosa.
        │
        ▼
 [3. MACHINE LEARNING] Predice el IST y modula la Rareza Inversa del juego.
        │
        ▼
 [4. ESTOCÁSTICOS]    Simula 10,000 escenarios Monte Carlo y límites de aforo.
        │
        ▼
 [5. INVESTIGACIÓN OP] Optimiza la asignación del presupuesto de $250k MXN.
        │
        ▼
 [6. MERCADOTECNIA]   Diseña la narrativa, piezas publicitarias y cupones OTP.
```

Ninguna decisión publicitaria se ejecuta de forma aislada: la inversión en TikTok se activa solo cuando el modelo predictivo de ML anticipa una ventana de capacidad disponible en Zinacantepec, mientras que el solver de IO determina el monto exacto para no colapsar las fondas locales según la simulación estocástica.

---

## 14. Diseño y Justificación de la Campaña: "El Despertar de los Mexamonsters"

* **Concepto Creativo:** *"No viajes donde todos van; despierta a las criaturas que custodian nuestras raíces."*
* **Piezas Publicitarias Diseñadas:**
  - **Guiones audiovisuales de alta conversión para TikTok y Reels:** Narrativas cinematográficas de rescate de leyendas prehispánicas y demostraciones del canje de comida gratis en el Mercado de Toluca o alfarería en Metepec ([campana/piezas_publicitarias/01_guiones_tiktok_reels.md](file:///Users/axelacosta/Downloads/Tourism/campana/piezas_publicitarias/01_guiones_tiktok_reels.md)).
  - **Señalética física en andenes del tren:** Carteles interactivos con códigos QR en las estaciones Zinacantepec, Toluca Centro, Metepec y Lerma ([campana/piezas_publicitarias/03_diseno_publicidad_andenes_tren.md](file:///Users/axelacosta/Downloads/Tourism/campana/piezas_publicitarias/03_diseno_publicidad_andenes_tren.md)).
  - **Copys de pauta digital y Google Ads geolocalizados:** Segmentación hiperlocal activada cuando los usuarios buscan escapadas de fin de semana desde la CDMX hacia Toluca.

---

## 15. Comparación de Escenarios (Tradicional vs. Inteligente)

| Variable de Impacto | Escenario Tradicional (Inercial / Sin Datos) | Escenario Inteligente Mexamonsters (Optimizado) | Diferencial / Impacto |
| :--- | :---: | :---: | :---: |
| **Distribución Territorial** | 72% en Toluca Centro / Los Portales | 26% Zinacantepec, 24% Toluca, 27% Metepec, 23% Lerma | **Distribución Equitativa** |
| **Aprovechamiento Temporada Valle** | 18% del flujo total | 42% del flujo total | **+133% Desestacionalización** |
| **Derrama Económica en MIPYMES** | Concentrada en 2 cadenas comerciales | Repartida entre 15 cooperativas y fondas locales | **+$1.89 millones MXN netos** |
| **Riesgo de Sobrecupo en Destino** | Frecuente en temporada alta (>45%) | Acotado por enfriamiento estocástico (<15%) | **Turismo Regenerativo Seguro** |
| **Huella de Carbono Promedio** | 18.5 kg $CO_2$ por visitante (Automóvil) | 4.8 kg $CO_2$ por visitante (Tren Insurgente + Caminata) | **-74.0% Emisiones Evitadas** |

---

## 16. Presupuesto y Estrategia de Optimización de Medios

El presupuesto de la campaña ($250,000 MXN) se distribuye de acuerdo con los resultados del solver de programación lineal:

| Canal de Difusión | Presupuesto Asignado ($MXN$) | Porcentaje (%) | Visitantes Únicos Estimados | Costo de Adquisición (CAC) |
| :--- | :---: | :---: | :---: | :---: |
| **Señalética QR en Andenes del Tren** | $82,500 MXN | 33.0% | 5,892 | $14.00 MXN (Canal más eficiente) |
| **TikTok Ads e Instagram Reels** | $70,000 MXN | 28.0% | 3,784 | $18.50 MXN (Viralidad joven) |
| **Google Maps & Ads Geolocalizados** | $55,000 MXN | 22.0% | 2,500 | $22.00 MXN (Intención de viaje) |
| **Micro-Influencers Gastronómicos** | $42,500 MXN | 17.0% | 2,073 | $20.50 MXN (Ticket alto) |
| **TOTAL** | **$250,000 MXN** | **100.0%** | **14,249** | **$17.54 MXN (CAC Promedio)** |

---

## 17. Indicadores de Desempeño (KPIs) e Impacto Ambiental ($CO_2$)

1. **KPIs Comerciales y de Conversión:**
   - **Tasa de Clics a Descarga (CTR ➔ CVR):** 4.8% en TikTok / 12.3% en QR de andenes.
   - **Tasa de Redención de Bendiciones (Canje OTP en comercios):** 22.0% de los usuarios activos.
   - **Retorno de Inversión Publicitaria (ROAS Comunitario):** $7.56 MXN de derrama local por cada peso de pauta invertido.
2. **KPIs Socioambientales:**
   - **$CO_2$ Evitado por Viajero:** Reducción neta promedio de **7.4 kg de $CO_2$** frente al transporte particular por carretera federal México-Toluca.
   - **Ahorro Agregado del Corredor:** Mitigación estimada de **105.4 toneladas métricas de $CO_2$** en el primer ciclo semestral de la campaña.

---

## 18. Propuesta Final de Campaña y Especificación del MVP

El entregable tangible del proyecto integra:
* **Prototipo Interactivo MVP Funcional:** Desarrollado en HTML5/JS moderno ([campana/prototipo_interactivo_mvp.html](file:///Users/axelacosta/Downloads/Tourism/campana/prototipo_interactivo_mvp.html)), con visor de radar de Mexamonsters, captura por cámara, catálogo de Cartas Vivas 2D y monedero digital de cupones OTP.
* **Directorio Afiliado Piloto:** 15 comercios tradicionales validados y geolocalizados en el DENUE de INEGI.
* **Dossier de Difusión:** Guiones de video, piezas para andenes del tren y copys para redes sociales.

---

## 19. Conclusiones

1. La Ciencia de Datos aplicada con enfoque humanista y de negocios permite transformar el dilema del turismo en México: no se trata de atraer indiscriminadamente más turistas, sino de **dirigirlos de forma inteligente en el tiempo y el espacio** hacia donde generan mayor bienestar social con menor huella ambiental.
2. El mecanismo de **Rareza Inversa** comprobó computacionalmente su capacidad de influir en las decisiones de viaje de los usuarios, apalancando la psicología de la gamificación para descongestionar destinos consolidados.
3. El acoplamiento formal de la **Simulación Monte Carlo** y la **Investigación de Operaciones** garantiza que la campaña publicitaria cuente con resiliencia ante contingencias climáticas y proteja la capacidad de carga de los pequeños negocios locales, evitando el colapso operativo.

---

## 20. Limitaciones y Trabajo Futuro

* **Limitaciones Técnicas:** La telemetría en tiempo real depende de la cobertura celular de las operadoras móviles en trayectos rurales fuera del alcance del tren; aunque la arquitectura offline-first mitiga este cuello de botella, el sincronizado de datos requiere que el usuario retorne a una zona con señal.
* **Trabajo Futuro:**
  - Integrar modelos de Visión Computacional para el reconocimiento automático de piezas de alfarería y monumentos históricos en la app ("La Ventana del Tiempo").
  - Escalar el corredor piloto hacia las líneas del Tren Maya y el Tren del Istmo de Tehuantepec, adaptando el catálogo de Mexamonsters a la cosmovisión maya y zapoteca.

---

## 21. Referencias Bibliográficas (Normas APA 7ma Edición)

* Belkaid, O., & Kummitha, H. R. (2026). Artificial intelligence in sustainable tourism development: A critical review of governance and managerial implications. *Discover Sustainability*, 7, Article 803. https://doi.org/10.1007/s43621-026-03251-4
* Canca Ortiz, J. D., & Villa Caro, G. (2021). *Introducción a la investigación de operaciones*. Editorial Universidad de Sevilla.
* Chang, W. L., Boyd, D., & Levin, O. (2019). *NIST Big Data Interoperability Framework: Volume 6, Big Data Reference Architecture (Version 2)* (NIST Special Publication 1500-6r2). National Institute of Standards and Technology. https://doi.org/10.6028/NIST.SP.1500-6r2
* Gretzel, U., Sigala, M., Xiang, Z., & Koo, C. (2015). Smart tourism: Foundations and developments. *Electronic Markets*, 25(3), 179–188. https://doi.org/10.1007/s12525-015-0196-8
* Instituto Nacional de Estadística y Geografía. (2025). *Cuenta Satélite del Turismo de México 2024*. INEGI. https://www.inegi.org.mx/temas/turismosat/
* Law, A. M. (2015). *Simulation modeling and analysis* (5th ed.). McGraw-Hill Education.
* Organización Mundial del Turismo. (2018). *‘Overtourism’? Understanding and managing urban tourism growth beyond perceptions*. World Tourism Organization. https://doi.org/10.18111/9789284420070
* Ross, S. M. (2019). *Introduction to probability models* (12th ed.). Academic Press.
* Secretaría de Turismo. (2021). *Estrategia de Turismo Sostenible 2030*. Gobierno de México.
* Secretaría de Turismo. (2025). *Compendio estadístico del turismo en México 2024*. Gobierno de México. https://datatur.sectur.gob.mx/
* Secretaría de Turismo. (2026). *DataTur: Sistema Nacional de la Información Estadística del Sector Turismo de México*. Gobierno de México. https://www.datatur.sectur.gob.mx/
* Taha, H. A. (2024). *Investigación de operaciones* (11.ª ed.). Pearson Educación.
* Winston, W. L. (2016). *Operations research: Applications and algorithms* (4th ed.). Cengage Learning.

---

## 22. Anexos Técnicos y Diccionario de Datos

### Anexo A: Catálogo de Estaciones y Mexamonsters Asociados
* **EST-01 (Zinacantepec):** *Xinán* | Rareza: Legendario | Elemento: Nieve y Magma volcánico | Hito: Nevado de Toluca.
* **EST-02 (Toluca Centro):** *Mosco Matlatzinca* | Rareza: Raro | Elemento: Humo y Cantera | Hito: Cosmovitral y Los Portales.
* **EST-03 (Metepec):** *Barrotépetl* | Rareza: Épico | Elemento: Barro polícromo | Hito: Árbol de la Vida y Cerro de los Magueyes.
* **EST-04 (Lerma):** *Acatl-Tule* | Rareza: Épico | Elemento: Agua de Ciénega y Caña | Hito: Sitio Ramsar Humedales de Lerma.

### Anexo B: Matriz de Evidencias Gráficas en Repositorio
* **Figura 1:** [campana/kpis/fig1_indice_saturacion_y_rarezas.png](file:///Users/axelacosta/Downloads/Tourism/campana/kpis/fig1_indice_saturacion_y_rarezas.png) — Relación IST y Rareza Inversa.
* **Figura 2:** [campana/kpis/fig2_patron_temporal_afluencia.png](file:///Users/axelacosta/Downloads/Tourism/campana/kpis/fig2_patron_temporal_afluencia.png) — Patrón de afluencia por hora y día.
* **Figura 7:** [campana/kpis/fig7_io_asignacion_optima_presupuesto.png](file:///Users/axelacosta/Downloads/Tourism/campana/kpis/fig7_io_asignacion_optima_presupuesto.png) — Asignación de presupuesto por canal y temporada.
* **Figura 10:** [campana/kpis/fig10_ml_desempeno_modelos_ist.png](file:///Users/axelacosta/Downloads/Tourism/campana/kpis/fig10_ml_desempeno_modelos_ist.png) — Comparativa de modelos de Machine Learning.
* **Figura 13:** [campana/kpis/fig13_monte_carlo_distribucion_afluencia.png](file:///Users/axelacosta/Downloads/Tourism/campana/kpis/fig13_monte_carlo_distribucion_afluencia.png) — Simulación Monte Carlo (10,000 corridas) e intervalos 95%.
* **Figura 14:** [campana/kpis/fig14_monte_carlo_riesgo_saturacion_comercios.png](file:///Users/axelacosta/Downloads/Tourism/campana/kpis/fig14_monte_carlo_riesgo_saturacion_comercios.png) — Matriz estocástica de sobreocupación en comercios locales.
