# provincia_junin_2026.py
# App informativa con datos reales sobre las elecciones en Junín (Perú) 2026
# Fuentes oficiales: RENIEC, ONPE, Diario Correo, Andina

import streamlit as st

st.set_page_config(page_title="Elecciones Junín 2026", page_icon="🇵🇪", layout="centered")

st.title("🇵🇪 Elecciones Generales 2026 — Región Junín")
st.subheader("Datos generales basados en fuentes oficiales (RENIEC, ONPE, Diario Correo, Andina)")

st.markdown("""
### 🗓️ Fecha estimada de elección
**12 de abril de 2026**

Ese día se realizarán las **Elecciones Generales del Perú**, en las que se elegirá:
- Presidente y vicepresidentes de la República  
- Senadores y Diputados  
- Representantes al Parlamento Andino  

**Fuente:** [ONPE - Elecciones Generales 2026](https://eg2026.onpe.gob.pe)
""")

st.divider()

st.markdown("""
### 📍 Datos de la Región Junín
Según el padrón publicado por el **RENIEC** y confirmado por la **ONPE**:

- Electores habilitados: **1,068,629 personas**  
- Mujeres: **544,011**  
- Hombres: **524,618**  
- Junín es la **7.ª región con más votantes del Perú**.  

**Fuente:** [RENIEC](https://identidad.reniec.gob.pe/b/junin-es-la-septima-region-con-mas-votantes-para-las-elecciones-generales-del-2026)
""")

st.divider()

st.markdown("""
### 🧾 Distribución por edad
- 18 a 29 años → **321,937 electores**  
- 30 a 59 años → **551,126 electores**  
- 60 años o más → **195,566 electores**  

**Fuente:** RENIEC, octubre 2025
""")

st.divider()

st.markdown("""
### 🗳️ Provincias con mayor número de electores en Junín

| Provincia | Electores habilitados |
|------------|------------------------|
| **Huancayo** | 469,269 |
| **Satipo** | 154,415 |
| **Chanchamayo** | 138,738 |
| **Tarma** | 76,373 |
| **Jauja** | 74,153 |

**Fuente:** RENIEC (2025)
""")

st.divider()

st.markdown("""
### ⚖️ Representación política de Junín
- **1 Senador** será elegido por la región Junín.  
- **5 Diputados** representarán a la región en el Congreso.  

**Fuente:** [Diario Correo](https://diariocorreo.pe/edicion/huancayo/elecciones-generales-2026-junin-elegira-a-un-senador-y-5-diputados-noticia)
""")

st.divider()

st.markdown("""
### 📋 Observaciones del padrón electoral
- **72,703 electores** deben renovar su DNI antes del *14 de octubre de 2025* para estar habilitados.  
- **3,978 electores** aún poseen DNI de menor de edad (color amarillo).  

**Fuentes:**  
- [RENIEC](https://www.gob.pe/institucion/reniec/noticias/1230871-junin-mas-de-72-mil-electores-deben-renovar-sus-dni-para-las-elecciones-generales-2026)  
- [Andina.pe](https://andina.pe/agencia/noticia-junin-es-septima-region-mayor-numero-votantes-para-elecciones-generales-del-2026-1019560.aspx)
""")

st.divider()

st.markdown("""
### 📰 Contexto regional
- Junín es una de las regiones con mayor participación electoral del centro del Perú.  
- Los temas más debatidos en la zona incluyen: **infraestructura vial, minería sostenible, educación rural y salud pública**.  
- Se espera una participación superior al **75 %** en las Elecciones 2026.  

**Proyección basada en participación histórica ONPE**
""")

st.caption("App creada con datos oficiales — Actualizada a octubre de 2025 — Fuentes: RENIEC, ONPE, Diario Correo, Andina.")
