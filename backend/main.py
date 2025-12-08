from fastapi import FastAPI
from dotenv import load_dotenv




app=FastAPI()


@app.get("/")
async def read_root():
    return {"Hello": "World"}