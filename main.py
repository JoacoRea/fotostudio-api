from fastapi import FastAPI
from models import Cliente, Sesion, EstadoSesion

app = FastAPI(
    title="FotoStudio API",
    description="API de gestión de sesiones fotográficas",
    version="0.1.0",
)


@app.get("/")
def root():
    return {"mensaje": "FotoStudio API funcionando"}