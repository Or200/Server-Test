from fastapi import FastAPI

def caesar_cipher(taxt: str, offset: int):
    pass



app = FastAPI()

@app.get("/")
def root():
    return {"massage": "Hello World"}

# @app.post("/caesar")
