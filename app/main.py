from fastapi import FastAPI

app = FastAPI(title = "dcheck")

devices = [
    {"id": 1, "name": "Router", "ip": "192.168.1.10"},
    {"id": 2, "name": "Google DNS", "ip": "8.8.8.8"},
]

@app.get("/")
def root():
    return {"status": "Monitoring backend running"}

@app.get("/devices")
def get_devices():
    return devices