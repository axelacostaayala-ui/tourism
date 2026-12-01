# Segmentación Estratégica y Fichas de Buyer Personas
## Proyecto: Mexamonsters (Turismo Sostenible y Gamificación)
**Licenciatura en Ciencias de Datos para Negocios — 5to Semestre (Universidad Rosario Castellanos)**  
**Área:** Mercadotecnia Digital y Experiencia de Usuario (UX)  
**Responsable:** Miembro 1 — Carrasco Sánchez Jessica Daniela (Product & Growth / Marketing Lead)

---

##  1. Justificación Cuantitativa de la Segmentación (Data-Driven)

A diferencia de la mercadotecnia turística tradicional que suele basarse en suposiciones demográficas generales, la definición de nuestras audiencias está estrictamente sustentada en los **microdatos de telemetría y aforos del proyecto** (`datos/processed/eventos_jugadores_telemetria.csv`, $N = 8,000$ eventos registrados en 500 usuarios piloto):

| Segmento / Arquetipo | Participación en la Muestra (%) | Eventos Totales en Piloto | Check-ins GPS / Escaneos QR | Mexamonsters Despertados | Canjes en Fondas y Talleres | Ahorro Promedio por Canje (MXN) | Estaciones Principales de Impacto |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :--- |
| **1. Familia Trabajadora** | **45.1%** | 3,610 | 1,479 | 349 | 193 | **$65.97 MXN** | Zinacantepec, Toluca Centro, Metepec |
| **2. Joven Mochilero (Gen Z)** | **32.1%** | 2,565 | 1,003 | 267 | 119 | **$69.22 MXN** | Metepec, Lerma, Zinacantepec |
| **3. Turista Cultural** | **13.6%** | 1,087 | 443 | 90 | 50 | **$61.24 MXN** | Toluca Centro, Metepec |
| **4. Adulto Mayor / Jubilado** | **9.2%** | 738 | 287 | 82 | 38 | **$65.55 MXN** | Zinacantepec, Lerma, Toluca Centro |
| **Totales Consolidados** | **100%** | **8,000** | **3,212** | **788** | **400** | **$66.74 MXN** | *Corredor Tren Insurgente* |

---

##  2. Matriz Comparativa de Motivaciones y Canales

```
┌────────────────────────────────────────────────────────────────────────────────────────┐
│                        MATRIZ DE VALOR POR BUYER PERSONA                               │
└────────────────────────────────────────────────────────────────────────────────────────┘

 [1. FAMILIA TRABAJADORA] ──► Motivación: Convivencia sana de bajo costo y ahorro familiar.
                              Canal: Facebook, Boca a boca, Señalética física en andenes.
                              Trigger de juego: Descuentos en barbacoa, gorditas y dulces.

 [2. JOVEN MOCHILERO]     ──► Motivación: Coleccionismo, reto a pie y contenido para redes.
                              Canal: TikTok, Instagram Reels, Comunidades Discord/Reddit.
                              Trigger de juego: Mexamonsters Legendarios, cartas 2D vivas.

 [3. TURISTA CULTURAL]    ──► Motivación: Patrimonio histórico, museos y artesanía de autor.
                              Canal: Google Maps, Revistas culturales, Boletines de turismo.
                              Trigger de juego: Visor "Ventana del Tiempo" y lore del Nahual.

 [4. ADULTO MAYOR]        ──► Motivación: Caminata tranquila, devoción, tradición y descanso.
                              Canal: Recomendación familiar, radio local, módulos en estaciones.
                              Trigger de juego: Dinámicas simples de validación sin fricción.
```

---

##  3. Índice de Fichas Individuales

Cada una de las siguientes fichas técnicas detalla el perfil psicográfico, demográfico, dolores del usuario (*pain points*), mapa de viaje (*Customer Journey Map*), arquetipo de jugador según la taxonomía de Bartle y la estrategia de captación publicitaria:

1. [Ficha 01: Familia Trabajadora ("Los Exploradores del Fin de Semana")](01_perfil_familia_trabajadora.md)
2. [Ficha 02: Joven Mochilero ("El Cazador de Mexamonsters Gen Z")](02_perfil_joven_mochilero.md)
3. [Ficha 03: Turista Cultural ("La Buscadora de Patrimonio y Raíces")](03_perfil_turista_cultural.md)
4. [Ficha 04: Adulto Mayor ("El Caminante de las Tradiciones")](04_perfil_adulto_mayor.md)
