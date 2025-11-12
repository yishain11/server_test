from fastapi import FastAPI, Request, Response
from models.bodies import CeasarBody, FenceBody
from controllers import fence as F, ceasar as C
import time
import json

app = FastAPI()


@app.middleware("http")
async def log_req(req: Request, call_next):
    print(f"got req: url: {req.url} method: {req.method}")
    response = await call_next(req)
    return response


@app.get("/test")
async def test():
    return {"msg": "hi from test"}


@app.get("/test/{name}")
async def save_name(name):
    with open("./names.txt", "a") as f:
        f.write(name)
        f.close()
    return {"msg": "saved user"}


@app.post("/ceasar")
async def ceasar_handler(body: CeasarBody):
    print(f"got req to ceasar with text: {body.text} and mode: {body.mode}")
    if body.mode == "decrypt":
        body.offset *= -1
    processed_text = C.ceaser_cipher(body.text, body.offset)
    print(f"processed_text: {processed_text}")
    return {"encrypted_text/dec": processed_text}


@app.get("/fence/encrypt")
async def fence_enc_handler(text: str):
    encrypted = F.fence_encrypt(text)
    return {"encrypted_text": encrypted}


@app.post("/fence/decrypt")
async def fence_dec_handler(body: FenceBody):
    decrypted = F.fence_decrypt(body.text)
    return {"decrypted": decrypted}
