from func import save_name, caesar_cipher, caesar_uncipher, fence_cipher, fence_uncipher
from fastapi import FastAPI
from pydantic import BaseModel

class CaesarCipher(BaseModel):
    text : str
    offset: int = 2
    mode : str = "encrypt" or "decrypt"
        
class FenceCipher(BaseModel):
    text : str


app = FastAPI()

@app.get("/test")
def get_test():
    return {"msg": "hi from test"}

@app.get("/test/{name}")
def get_save_name(name):
    save_name(name)
    return {"msg": "saved user"}

@app.post("/caesar")
def post_caesar_cipher(massage: CaesarCipher):
    if massage.mode == "encrypt":
        return {"encrypted_text": caesar_cipher(massage.text, massage.offset)}
    if massage.mode == "decrypt":
        return {"decrypted_text": caesar_uncipher(massage.text, massage.offset)}
    
@app.get("/fence/encrypt/{text}")
def post_caesar_cipher(text):
    return {"encrypted_text": fence_cipher(text)}
  
    
@app.post("/fence/decrypt")
def post_caesar_cipher(massage: FenceCipher):
    return {"decrypted_text": fence_uncipher(massage.text)}





