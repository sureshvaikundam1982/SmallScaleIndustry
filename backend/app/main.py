from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel

app = FastAPI()

# Enable CORS
app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:5173"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

products = [
    {"id": 1, "name": "Laptop", "price": 50000}
]

class Login(BaseModel):
    email: str
    password: str

@app.post("/login")
def login(req: Login):
    return {
        "token": "demo-jwt-token",
        "user": req.email
    }

@app.get("/products")
def get_products():
    return products