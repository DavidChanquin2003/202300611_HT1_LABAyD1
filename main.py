from fastapi import FastAPI

app = FastAPI()

@app.get("/perfil")
def obtener_perfil():
    return {
        "nombre": "David Arturo Chanquin Velásquez",
        "cancion_favorita": "Lo Siento BB"
    }