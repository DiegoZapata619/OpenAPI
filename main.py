from fastapi import FastAPI

app = FastAPI()

#Prueba preliminar de que todo furula
#El get "/" es para definir la raiz
@app.get("/")
def home ():
    return {"mensaje": "hola mundillo"}