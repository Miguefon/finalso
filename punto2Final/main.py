from fastapi import FastAPI
from pydantic import BaseModel
import boto3
import csv
import io

app = FastAPI(title="API EC2 + S3 | Final SO 2025")

# Nombre del bucket S3
BUCKET_NAME = "bucketfinalmf"
FILE_NAME = "personas.csv"
REGION = "us-east-1"

# Cliente S3
s3 = boto3.client("s3", region_name=REGION)

# Modelo Pydantic para validar entrada
class Persona(BaseModel):
    nombre: str
    edad: int
    altura: float

@app.post("/insert")
async def insert_persona(persona: Persona):
    """
    Recibe los datos de una persona, valida con Pydantic,
    y los guarda (o actualiza) en un CSV dentro del bucket S3.
    """
    csv_buffer = io.StringIO()

    try:
        # Intentar descargar el CSV existente
        s3.download_fileobj(BUCKET_NAME, FILE_NAME, csv_buffer)
        csv_buffer.seek(0)
        reader = list(csv.reader(csv_buffer))
    except Exception:
        # Si no existe, crear cabecera
        reader = [["nombre", "edad", "altura"]]

    # Añadir nueva fila
    reader.append([persona.nombre, persona.edad, persona.altura])

    # Sobrescribir el CSV
    csv_buffer = io.StringIO()
    writer = csv.writer(csv_buffer)
    writer.writerows(reader)
    csv_buffer.seek(0)

    # Subir al bucket S3
    s3.upload_fileobj(io.BytesIO(csv_buffer.getvalue().encode()), BUCKET_NAME, FILE_NAME)

    return {"mensaje": "Datos guardados correctamente en S3"}

@app.get("/filas")
def contar_filas():
    try:
        # Descarga el archivo desde S3
        response = s3.get_object(Bucket=BUCKET_NAME, Key=FILE_NAME)
        contenido = response["Body"].read().decode("utf-8")

        # Divide el contenido por líneas
        lineas = [linea for linea in contenido.strip().split("\n") if linea.strip()]

        # Si solo hay la cabecera, devuelve 0
        filas = len(lineas) - 1 if len(lineas) > 1 else 0

        return {"filas": filas}
    except Exception as e:
        return {"error": str(e)}

