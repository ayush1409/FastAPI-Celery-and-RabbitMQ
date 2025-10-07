from celery import Celery
import os
import time
from uuid import uuid4

rabbitmq_user = os.getenv("RABBITMQ_DEFAULT_USER", "user")
rabbitmq_password = os.getenv("RABBITMQ_DEFAULT_PASS", "password")
rabbitmq_host = os.getenv("RABBITMQ_HOST", "rabbitmq")

celery_app = Celery(
    "worker",
    broker=f"amqp://{rabbitmq_user}:{rabbitmq_password}@{rabbitmq_host}:5672//",
    backend="rpc://",
    include=['tasks']
)

celery_app.set_default()

@celery_app.task(name="send-email-verification")
def send_email(email: str, message: str):
    print(f"Sending email to {email}...")
    time.sleep(5)   # sample delay
    print(f"Email sent successfully to {email} with message: {message}")
    return {"id": uuid4(), "message": "Task executed successfully."}

