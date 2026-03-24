from fastapi import FastAPI
import uvicorn

app=FastAPI()

@app.get("/")

# async def root():
#     return {"message": "Holaaaa"}

def home():
    return "Bienvenido a la APIRest de Eventos"

if __name__ == '__main__':
   uvicorn.run("main:app",reload=True)
