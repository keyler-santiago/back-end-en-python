
# * API REST: Interfaz de programación de aplicaciones para compartir recursos

from typing import List, Optional
import uuid
from fastapi import FastAPI, HTTPException
from pydantic import BaseModel

# * Inicializamos una variable donde tendrá todas las características de una API REST
app = FastAPI()

# * Acá definimos el modelo
class Curso(BaseModel):
    id: Optional[str] = None
    nombre: str
    descripcion: Optional[str] = None
    nivel: str
    duracion: int

# * Simularemos una base de datos

cursosDB = []

# * CRUD: Read (lectura) GET ALL: leeremos todos los cursos que hayan en la db

@app.get('/cursos/', response_model=List[Curso])
def obtenerCursos ():
    return cursosDB

# * CRUD: Create (escribir) POST: agregaremos un nuevo recurso a nuestra base de datos

@app.post('/cursos/', response_model=Curso)
def crearCurso(curso:Curso):
    curso.id = str(uuid.uuid4()) # ? Usamos UUID para generar un ID único e irrepetible
    cursosDB.append(curso)
    return curso

# * CRUD: Read (lectura) GET (individual): Leeremos el curso que coincida con el ID que pidamos

@app.get('/cursos/{cursoId}', response_model=Curso)
def obtenerCurso (cursoId:str):
    curso = next((curso for curso in cursosDB if curso.id == cursoId), None) # ? Con next tomamos la primera coincidencia del array devuelto
    if curso is None:
        raise HTTPException(status_code=404, detail='Curso no encontrado')
    return curso

# * CRUD: Update (Actualizar/Modificar) PUT: Modificaremos un recurso que coincida con el ID que mandemos
@app.put('/cursos/{cursoId}', response_model=Curso)
def actualizarCurso(cursoId:str, cursoActualizado:Curso):
    curso = next((curso for curso in cursosDB if cursoId == cursoId), None) # ? Con next tomamos la primera coincidencia del array devuelto
    if curso is None:
        raise HTTPException(status_code=404, detail='Curso no encontrado')
    cursoActualizado.id = cursoId
    index = cursosDB.index(curso) # ? Buscamos el índice exacto donde está el curso en nuestra lista(DB)
    cursosDB[index] = cursoActualizado
    return cursoActualizado

# * CRUD: Delete (Borrado/baja) DELETE: Eliminaremos un recurso que coincida con el ID que mandemos 
@app.delete('/cursos/{cursoId}', response_model=Curso)
def eliminarCurso(cursoId:str):
    curso = next((curso for curso in cursosDB if cursoId == cursoId), None) # ? Con next tomamos la primera coincidencia del array devuelto
    if curso is None:
        raise HTTPException(status_code=404, detail='Curso no encontrado')
    cursosDB.remove(curso)
    return curso