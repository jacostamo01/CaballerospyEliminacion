# main.py - Microservicio de ELIMINACIÓN
import os

from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from dotenv import load_dotenv
from pymongo import MongoClient
from bson import ObjectId

load_dotenv()

MONGO_URI = os.getenv("MONGO_URI")
MONGO_DB = os.getenv("MONGO_DB", "caballerosdb")
MONGO_COLLECTION = os.getenv("MONGO_COLLECTION", "caballeros")

client = MongoClient(MONGO_URI)
db = client[MONGO_DB]
caballeros_col = db[MONGO_COLLECTION]

app = FastAPI(title="MS Eliminación Caballeros")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["*"],
    allow_headers=["*"],
)


@app.delete("/caballeros/{id}")
def eliminar_caballero(id: str):
    """
    DELETE /caballeros/{id}
    id = _id del documento en Mongo
    """
    try:
        oid = ObjectId(id)
    except Exception:
        raise HTTPException(status_code=400, detail="ID inválido")

    result = caballeros_col.delete_one({"_id": oid})
    if result.deleted_count == 0:
        raise HTTPException(status_code=404, detail="Caballero no encontrado")

    return {"ok": True, "mensaje": "Caballero eliminado correctamente"}
