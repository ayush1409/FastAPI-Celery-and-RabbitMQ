from fastapi import FastAPI, status
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel, EmailStr
from tasks import send_email

app = FastAPI()

app.add_middleware(
    CORSMiddleware,
    allow_origins=[
        "http://localhost:8001",
    ],
    allow_credentials=True,
    allow_methods=["*"],  # Allows all methods (GET, POST, PUT, DELETE, etc.)
    allow_headers=["*"],  # Allows all headers
)

class UserRegister(BaseModel):
    email: EmailStr
    password: str

@app.get("/", status_code=status.HTTP_200_OK)
async def health():
    return {"message": "Welcome, app is running!"}

@app.post("/register", status_code=status.HTTP_201_CREATED)
async def register_user(user_data: UserRegister):
    task = send_email.delay(user_data.email, "User added successfully")
    # print(task)
    return {"message": "User registered, soon will recieve a email", "task_id": task.id}
