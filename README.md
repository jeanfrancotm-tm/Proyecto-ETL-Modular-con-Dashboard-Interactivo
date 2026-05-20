# Proyecto ETL Modular + Dashboard Analítico | Ingeniería de Datos

Desarrollo de una solución de ingeniería de datos orientada a transformar un proceso ETL monolítico en una arquitectura modular y preparada para entornos productivos.  

El proyecto resuelve la necesidad de una empresa textil peruana que consolidaba pedidos manualmente desde archivos CSV y listas de precios en Excel, sin persistencia, trazabilidad ni herramientas de análisis.  

La solución implementa un pipeline ETL desarrollado en Python y Pandas para la extracción, validación, transformación y consolidación de datos, incorporando persistencia en SQLite, configuración desacoplada mediante variables de entorno, logging estructurado, manejo robusto de errores e idempotencia en la carga de datos.

Adicionalmente, se desarrolló un dashboard interactivo en Streamlit conectado directamente a la base de datos SQLite, permitiendo a los analistas explorar métricas comerciales mediante filtros dinámicos, KPIs y visualizaciones analíticas en tiempo real.

La arquitectura fue diseñada siguiendo buenas prácticas de Data Engineering, incluyendo separación de responsabilidades, queries parametrizadas, uso de context managers, monitoreo operativo mediante logs y componentes reutilizables orientados a escalabilidad y mantenibilidad.
---

# Objetivos del Proyecto

Transformar un proceso ETL básico y monolítico en una solución profesional con:

- Arquitectura modular
- Persistencia en SQLite
- Manejo de errores específicos
- Sistema de logging dual
- Variables de entorno con `.env`
- Dashboard interactivo en Streamlit
- Idempotencia en cargas ETL

---

# Arquitectura del Proyecto

```text
├── data/
│   ├── pedidos.csv
│   └── precios.xlsx
│
├── etl/
│   ├── __init__.py
│   ├── carga.py
│   └── extraccion.py
│   └── Transformacion.py
│
├── Screenshots/
│   ├── resultado consola.png
│   ├── resultado dashboard.png
│
├── .env.example
├── app.py
├── config.py
├── main.py
├── requirements.txt
├── README.md

```

---

# Tecnologías Utilizadas

- Python 3.x
- Pandas
- SQLite3
- Streamlit
- Plotly Express
- python-dotenv
- Logging

---

# Funcionalidades Implementadas

## ETL Modular

- Extracción desde CSV y Excel
- Transformación y consolidación de datos
- Persistencia en SQLite
- Inserción idempotente
- Logging en consola y archivo
- Manejo de errores específicos

## Base de Datos SQLite

Tabla creada:

```sql
pedidos_consolidado
```

Características:

- Queries parametrizadas (`?`)
- Uso de context manager
- Prevención de duplicados
- Carga automática de registros válidos

## Dashboard Streamlit

Filtros dinámicos:

- RUC
- Categoría
- Fecha desde
- Fecha hasta

Visualizaciones:

- Tabla de pedidos filtrados
- KPIs principales
- Tendencia de ventas por fecha
- Gráfico interactivo con Plotly

---

# Variables de Entorno

El proyecto utiliza un archivo `.env`.

Ejemplo:

```env
CSV_PATH=data/pedidos.csv
EXCEL_PATH=data/precios.xlsx
DB_PATH=data.db
LOG_PATH=etl.log
```

Plantilla incluida en:

```text
.env.example
```

---

# Instalación

## 1. Clonar repositorio

```bash
git clone https://github.com/TU_USUARIO/TU_REPOSITORIO.git
cd TU_REPOSITORIO
```

## 2. Crear entorno virtual

Windows:

```bash
python -m venv venv
venv\Scripts\activate
```

Linux/Mac:

```bash
python3 -m venv venv
source venv/bin/activate
```

## 3. Instalar dependencias

```bash
pip install -r requirements.txt
```

---

# Ejecución ETL

Ejecutar pipeline:

```bash
python main.py
```

Resultado esperado:

- Creación de SQLite
- Creación de tabla `pedidos_consolidado`
- Inserción de 47 registros válidos
- Generación de logs

---

# Ejecución Dashboard

Iniciar Streamlit:

```bash
streamlit run app.py
```

Abrirá automáticamente:

```text
http://localhost:8501
```

---

# Logging Implementado

El sistema de logging utiliza:

- Handler consola
- Handler archivo `.log`

Formato:

```text
timestamp | nivel | mensaje
```

Ejemplo:

```text
2026-04-29 13:00:00 | INFO | Inicio proceso ETL
```

---

# Manejo de Errores

Errores controlados:

- `FileNotFoundError`
- `pd.errors.ParserError`
- `sqlite3.Error`
- `KeyError`
- `ValueError`

Todos los errores son registrados en logs antes de finalizar el proceso.

---

# Idempotencia

La ejecución del ETL es idempotente.

Cada ejecución:

1. Elimina tabla previa
2. Recrea estructura
3. Inserta nuevamente los registros válidos

Esto evita duplicados en la base de datos.

---

# KPIs del Dashboard

El dashboard muestra:

- Número total de pedidos
- Venta total
- Costo total
- Margen total

---

# Visualización

El gráfico de líneas permite analizar:

- Tendencia de ventas por fecha
- Comparación entre categorías
- Evolución temporal de ingresos

---

# Buenas Prácticas Aplicadas

- Separación por responsabilidades
- Variables sensibles fuera del código
- Código reutilizable y mantenible
- Persistencia desacoplada
- Queries seguras parametrizadas
- Caché de datos en Streamlit
- Arquitectura escalable

---

# Autor: Jan Franco Tacca Moran

Proyecto desarrollado como solución técnica de Ingeniería de Datos usando Python, SQLite y Streamlit.

---