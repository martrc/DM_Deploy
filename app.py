import os
import joblib  
import numpy as np
from litestar import Litestar, post
from litestar.static_files import create_static_files_router

# -------------------------------------------------------------------------
# Simuladores de Modelos (Mockups) para Datos Meteorológicos
# -------------------------------------------------------------------------
def simular_prediccion_lluvia(datos):
    # Simula si lloverá (1) o no lloverá (0) basado en humedad y presión
    humedad = datos.get("humedad", 0)
    presion = datos.get("presion", 1013)
    
    if humedad > 80 and presion < 1005:
        return {"resultado": 1, "probabilidad_lluvia": 0.88, "alerta": "Alta probabilidad de precipitación."}
    return {"resultado": 0, "probabilidad_lluvia": 0.15, "alerta": "Condiciones estables. No se esperan lluvias."}

def simular_segmentacion_climatica(datos):
    # Simula la segmentación del clima del día (K-Means)
    temperatura = datos.get("temperatura", 0)
    viento = datos.get("viento", 0)
    
    if temperatura > 30 and viento < 15:
        cluster = "Día Cálido y Estático"
    elif temperatura < 15 and viento > 30:
        cluster = "Día Frío y Ventoso"
    else:
        cluster = "Día Templado Estándar"
        
    return {"cluster_id": 1, "categoria": cluster, "descripcion": "Clasificación de las condiciones atmosféricas diarias."}

# -------------------------------------------------------------------------
# ENDPOINTS DE LA API
# -------------------------------------------------------------------------

@post("/api/predict")
async def predict_handler(data: dict) -> dict:
    """ Endpoint Supervisado: Predicción de lluvia """
    # Futuro: model = joblib.load("modelos/modelo_clasificacion_clima.pkl")
    resultado = simular_prediccion_lluvia(data)
    return {"status": "success", "data": resultado}

@post("/api/segment")
async def segment_handler(data: dict) -> dict:
    """ Endpoint No Supervisado: Segmentación climática """
    # Futuro: kmeans = joblib.load("modelos/modelo_kmeans_clima.pkl")
    resultado = simular_segmentacion_climatica(data)
    return {"status": "success", "data": resultado}

# Configuración y Frontend
static_router = create_static_files_router(path="/", directories=["static"], html_mode=True)
app = Litestar(route_handlers=[predict_handler, segment_handler, static_router])