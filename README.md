# 📊 Dashboard de Análisis de Ventas

Una aplicación web interactiva diseñada para empresas proveedoras de materiales de construcción, que permite cargar, analizar y comparar reportes de ventas de múltiples clientes de forma sencilla y visual.

![Python](https://img.shields.io/badge/Python-3776AB?style=for-the-badge&logo=python&logoColor=white)
![Streamlit](https://img.shields.io/badge/Streamlit-FF4B4B?style=for-the-badge&logo=streamlit&logoColor=white)
![Pandas](https://img.shields.io/badge/Pandas-150458?style=for-the-badge&logo=pandas&logoColor=white)
![Plotly](https://img.shields.io/badge/Plotly-3F4F75?style=for-the-badge&logo=plotly&logoColor=white)

## 📋 Descripción del Proyecto

Esta herramienta transforma reportes de ventas en formato Excel en dashboards interactivos, permitiendo a los usuarios obtener insights clave sobre su rendimiento de ventas sin necesidad de conocimientos técnicos en análisis de datos.

La aplicación permite:
- Analizar individualmente los datos de cada cliente.
- Comparar el rendimiento entre todas las empresas cargadas.
- Visualizar productos más vendidos, distribución de facturas y métricas clave (KPIs).

---

## ⚠️ **Advertencia Importante sobre el Formato de los Datos**

Esta aplicación está diseñada para funcionar con un formato de reporte de Excel **muy específico**, generado por un sistema automatizado. **El uso de reportes con una estructura diferente (nombres de columnas, orden, tipos de datos) producirá errores o resultados incorrectos.**

El archivo Excel de entrada **debe** contener las siguientes columnas con estas características:

| Nombre de Columna en Excel | Descripción | Formato Esperado |
| :--- | :--- | :--- |
| `Número` | Número único de la factura. | Texto (ej: `FT-12345/24`) |
| `Fecha` | Fecha de la transacción. | Fecha (ej: `04/11/2024`) |
| `Importe ` | Total de la factura (se repite por línea). | Número con coma decimal (ej: `2059,23`) |
| `Estado` | Estado de la factura (ej: `Cerrado`). | Texto |
| `Código` | Código único del producto. | Texto |
| `Descripción` | Nombre completo del producto. | Texto |
| `Cant.` | Cantidad de unidades vendidas. | Número |
| `UM` | Unidad de Medida. | Texto (ej: `M`, `U`) |
| `Precio ` | Precio unitario del producto. | Número con coma decimal |
| `Importe .1` | **Importe total de la línea de producto**. | Número con coma decimal |

---

## ✨ Características Principales

- 🚀 **Carga Múltiple:** Sube y procesa varios reportes de Excel al mismo tiempo.
- 📈 **Análisis Individual:** Profundiza en los datos de una empresa específica.
- 📊 **Análisis Comparativo:** Compara el rendimiento entre todas las empresas cargadas.
- 🎯 **KPIs Clave:** Visualiza métricas importantes como Ingreso Total, N° de Facturas y Productos Vendidos.
- 📉 **Gráficos Interactivos:** Explora datos con gráficos de barras e histogramas dinámicos creados con Plotly.
- 📋 **Tablas Detalladas:** Consulta los registros de facturas en una tabla scrolleable.
- 📊 **Análisis Estadístico:** Obtén un resumen estadístico automático de los importes de venta.
- 🎨 **Interfaz Profesional:** Diseño limpio y moderno, optimizado para la facilidad de uso.

---

## 🛠️ Stack Tecnológico

- **Python 3.8+**
- **Streamlit:** Para la creación de la interfaz web interactiva.
- **Pandas:** Para la manipulación y análisis de datos.
- **Plotly:** Para la generación de visualizaciones interactivas.
- **Openpyxl:** Para la lectura de archivos `.xlsx`.

---

## 📦 Instalación y Puesta en Marcha

Sigue estos pasos para ejecutar la aplicación en tu máquina local.

### Prerrequisitos

- Asegúrate de tener [Python 3.8 o superior](https://www.python.org/downloads/) instalado.

### Crear el entorno virtual
python -m venv venv

#### Activar el entorno virtual
- **En Windows:**
venv\Scripts\activate
- **En macOS/Linux:**
source venv/bin/activate


### 1. Clonar el Repositorio
```bash
git clone https://github.com/tu-usuario/tu-repositorio.git
cd tu-**repositorio**




