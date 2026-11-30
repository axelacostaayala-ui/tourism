# Mexamonsters: Turismo Sostenible y Exploración Gamificada

> **Aplicación móvil de turismo sostenible y exploración lúdica (*monster-collecting*) que descentraliza los flujos de visitantes en México mediante un sistema de rareza inversa y beneficios directos para la economía local.**

Proyecto integrador correspondiente al **Problema Prototípico de 5to Semestre** de la Licenciatura en Ciencias de Datos para Negocios de la **Universidad Rosario Castellanos**.

* **Equipo de Alumnos:**
  * **Miembro 1:** Hernández Monroy Diana Victoria (*Product & Growth / Marketing Lead*)
  * **Miembro 2:** Acosta Ayala Kevin Axel (*Data Engineering & ML Lead*)
  * **Miembro 3:** Carrasco Sánchez Jessica Daniela (*Operations Research & Quants Lead*)
* **Docente Asesor:** Rafael Mena
* **Grupo:** 501
* **Ciclo Académico:** 2026-2

---

## 🎮 1. Visión del Producto y Mecánicas Clave

En México, el turismo masivo se concentra en unos pocos polos saturados provocando *overtourism*, alza desmedida de costos y daño ambiental, mientras que los municipios periféricos y pueblos con riqueza cultural y comunitaria no reciben derrama económica suficiente.

**Mexamonsters** aborda este problema a través de un juego de exploración en el mundo real:
1. **Los Mexamonsters:** Criaturas y espíritus protectores inspirados en alebrijes, fauna endémica, nahuales y tradiciones artesanales de cada localidad.
2. **Mecánica de Desbloqueo Físico:** El viajero activa el radar geolocalizado en la zona, recorre de 1 a 3 Puntos de Interés (miradores, talleres artesanales, mercados) y valida su presencia física mediante GPS + escaneo de Códigos QR en sitio.
3. **Cartas Vivas 2D:** El Mexamonster despierta en una carta coleccionable 2D con microanimaciones fluidas (Lottie / Rive).
4. **Bendiciones Económicas:** Desbloquear al Mexamonster otorga un cupón de descuento digital para consumir en comercios locales afiliados (fondas, talleres de artesanos, ecoturismo).
5. **Sistema de Rareza Inversa:** 
   * Polos hiper-turísticos saturados albergan Mexamonsters **Comunes** (con bajas recompensas).
   * Pueblos emergentes y turismo comunitario albergan Mexamonsters **Raros, Épicos y Legendarios** (con los mayores descuentos, recompensas y prestigio).
6. **Módulos de IA y Memoria Histórica:** 
   * **Chatbot "El Nahual Guía":** Asistente inteligente que da pistas en verso y responde dudas históricas y gastronómicas.
   * **Ventana del Tiempo:** Filtro de cámara ligero que sobrepone fotografías de archivo histórico para ver cómo lucía el lugar hace un siglo.

---

## ⚙️ 2. Arquitectura Técnica del MVP (Bajo Costo / Alto Impacto)

* **Enfoque Visual:** Cartas Vivas 2D con microanimaciones ligeras en Lottie / Rive (descartando 3D y AR compleja para la fase inicial).
* **Modo Offline-First:** Descarga de paquetes de guías locales y validación de logros en almacenamiento local (SQLite/Hive) para operar sin problemas en zonas rurales sin cobertura celular.
* **Integración con Google Maps:** Generación de enlaces directos (*Deeplinking*) para iniciar navegación peatonal hacia los Puntos de Interés.
* **Módulo de Comercio Local Sin Hardware:** Validación de cupones mediante códigos OTP de 4 dígitos o QR dinámico sin necesidad de terminales costosas para el locatario.

---

## 🎓 3. Articulación con las 6 Asignaturas (UCAs)

| Materia / UCA | Rol y Aplicación en "Mexamonsters" |
| :--- | :--- |
| **1. Herramientas Big Data** | Ingesta masiva de eventos de juego (GPS, escaneo QR, canjes de Mexamonsters) y almacenamiento distribuido (PostgreSQL/PostGIS) junto con microdatos DENUE INEGI y aforos oficiales. |
| **2. Minería de Datos** | Detección de patrones temporales de afluencia (identificación de horarios valle) y clustering de municipios por potencial turístico desaprovechado. |
| **3. Machine Learning** | Modelo predictivo del **Índice de Saturación Turística (IST)** que calcula dinámicamente la rareza de los Mexamonsters y motor de recomendación de rutas personalizadas ([docs/MODELO_APRENDIZAJE_MAQUINA.md](docs/MODELO_APRENDIZAJE_MAQUINA.md)). |
| **4. Modelos Estocásticos** | Simulación **Monte Carlo (10,000 corridas)** e intervalos de confianza 95% para evaluar el riesgo de saturar la capacidad de carga de fondas y talleres locales ([docs/MODELO_ESTOCASTICO_MONTE_CARLO.md](docs/MODELO_ESTOCASTICO_MONTE_CARLO.md)). |
| **5. Investigación de Operaciones** | Optimización matemática (PuLP/HiGHS) de la asignación del presupuesto ($250,000 MXN) y distribución óptima de cupones para maximizar la derrama local ([docs/MODELO_INVESTIGACION_OPERACIONES.md](docs/MODELO_INVESTIGACION_OPERACIONES.md)). |
| **6. Mercadotecnia Digital** | **Estudios de Mercado y Competencia (UCAs Mercadotecnia Digital)**:<br>• **Estudio Interno y de Oferta (Actividad 3):** [ESTUDIO_DE_MERCADO_MEXAMONSTERS.md](docs/ESTUDIO_DE_MERCADO_MEXAMONSTERS.md).<br>• **Estudio de Mercado Externo PESTEL (Actividad 4):** [ESTUDIO_DE_MERCADO_EXTERNO_PESTEL.md](docs/ESTUDIO_DE_MERCADO_EXTERNO_PESTEL.md).<br>• **Benchmarking de Competencia (Actividad 5):** [BENCHMARKING_MERCADO_COMPETENCIA.md](docs/BENCHMARKING_MERCADO_COMPETENCIA.md).<br>• **Informe Técnico Integrador Oficial (30-40 pp):** [INFORME_TECNICO_INTEGRADOR_MEXAMONSTERS.md](docs/INFORME_TECNICO_INTEGRADOR_MEXAMONSTERS.md). |

---

## 📁 4. Estructura del Repositorio

```text
Tourism/
├── README.md                      # Presentación general del proyecto y arquitectura
├── PLAN_DE_ACCION.md              # Cronograma de 16 semanas, backlog y 3 entregas
├── problema prototípico 5to...pdf # Documento oficial de la Universidad
├── docs/                          # Documentación conceptual, técnica y de mercado
│   ├── DOSSIER_CAMPANA_PUBLICITARIA_INTEGRAL.md # Estrategia 360°, piezas, pauta y coloquio
│   ├── INFORME_TECNICO_INTEGRADOR_MEXAMONSTERS.md # Informe Técnico Oficial (23 secciones)
│   ├── ACTIVIDAD_6_BUYER_PERSONA.md         # Construcción formal de 3 Buyer Personas (K-Means/PCA)
│   ├── MODELO_ESTOCASTICO_MONTE_CARLO.md    # Simulación Monte Carlo e Incidente Crítico
│   ├── BENCHMARKING_MERCADO_COMPETENCIA.md  # Benchmarking de Competidores (Actividad 5)
│   ├── ESTUDIO_DE_MERCADO_EXTERNO_PESTEL.md # Estudio PESTEL externo completo (Actividad 4)
│   ├── ESTUDIO_DE_MERCADO_MEXAMONSTERS.md   # Estudio de Mercado interno y de oferta (Actividad 3)
│   ├── MODELO_INVESTIGACION_OPERACIONES.md  # Formulación y optimización matemática (IO)
│   ├── MODELO_APRENDIZAJE_MAQUINA.md        # Modelos predictivos de IST y Recomendador
│   ├── PIVOT_APP_GAMIFICADA.md    # Especificación completa del MVP y backlog
│   ├── ASIGNACION_ROLES_Y_ACTIVIDADES.md  # Asignación de roles y entregables (3 integrantes)
│   ├── BASE_DE_DATOS_TEMPORADAS_TURISMO.md # Documentación técnica base CETM 2024 SQLite
│   ├── CONCEPTO_NODOS_VIVOS.md    # Fundamento conceptual y diagnóstico previo
│   └── PROPUESTA_ESTADO_Y_DATOS.md# Análisis comparativo de corredores territoriales
├── datos/                         # Conjuntos de datos y diccionarios
│   ├── raw/                       # Datasets crudos (INEGI, SECTUR, DataTur)
│   └── processed/                 # Datasets limpios (catalogo_mexamonsters.csv, telemetría, IST)
├── notebooks/                     # Scripts y Jupyter Notebooks organizados por UCA
│   ├── 01_big_data_etl/           # Pipelines de ingesta y simulación de telemetría
│   ├── 02_mineria_datos/          # Algoritmo de rareza inversa, EDA y SQLite CETM2024
│   ├── 03_machine_learning/       # Algoritmo de rareza inversa y recomendador
│   ├── 04_modelos_estocasticos/   # Simulaciones Monte Carlo de capacidad de carga
│   └── 05_optimizacion_io/        # Optimización matemática de cupones y pauta
├── campana/                       # Recursos de mercadotecnia digital
│   ├── buyer_personas/            # Fichas técnicas de los 3 segmentos de mercado
│   │   ├── segmento_1_explorador_completista.md # Gamers & Geeks (Viralidad)
│   │   ├── segmento_2_turista_consciente.md     # Mochilero Cultural (Impacto sustentable)
│   │   └── segmento_3_familias_jovenes.md       # Familias con niños (Volumen económico)
│   ├── mapa_interactivo_corredor_mexamonsters.html # Mapa interactivo Folium
│   ├── piezas_publicitarias/      # Guiones para TikTok, copys y diseños de cartas 2D
│   └── kpis/                      # Figuras analíticas (IST, estacionalidad, derrama económica)
└── modelos/                       # Modelos entrenados y serializados (.pkl, .joblib)
```

---

## 🗓️ 5. Plan de Entregas Parciales

* **Entrega 1 (Semana 5):** Delimitación del Corredor Piloto (Tren El Insurgente), catálogo inicial de Mexamonsters y comercios, arquitectura Big Data, bases procesadas y wireframes UX.
* **Entrega 2 (Semana 10):** Algoritmo de Machine Learning de Rareza Inversa, prototipo del Chatbot IA ("El Nahual Guía"), simulaciones estocásticas Monte Carlo y modelo de optimización de Investigación de Operaciones.
* **Entrega 3 (Semana 13):** Prototipo funcional del MVP de la app (modo offline-first), campaña de mercadotecnia digital gamificada (Estudio de Mercado, Buyer Personas y pauta digital) y borrador avanzado del Informe Técnico.
* **Entrega Final y Coloquio (Semana 15 - 16):** Informe Técnico definitivo (30-40 páginas), repositorio completo y defensa oral en el Coloquio de la Licenciatura (15 min).
