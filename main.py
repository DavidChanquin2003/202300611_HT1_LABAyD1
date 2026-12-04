from fastapi import FastAPI

app = FastAPI()

@app.get("/perfil")
def obtener_perfil():
    return {
        "nombre": "David Arturo Chanquin Velásquez",
        "album_favorito": "Minutes to Midnight de Linkin Park"
    }