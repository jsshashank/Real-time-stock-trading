from fastapi import FastAPI, Request
from fastapi.responses import HTMLResponse
from fastapi.templating import Jinja2Templates
from threading import Thread
import uvicorn

from trader import real_time_training_loop, shared_state, state_lock

app = FastAPI()
templates = Jinja2Templates(directory="templates")


# Start DRL engine in background thread
def start_engine():
    real_time_training_loop("GC=F")


@app.on_event("startup")
def startup_event():
    thread = Thread(target=start_engine, daemon=True)
    thread.start()


@app.get("/", response_class=HTMLResponse)
def dashboard(request: Request):
    return templates.TemplateResponse("dashboard.html", {"request": request})


@app.get("/status")
def get_status():
    with state_lock:
        return shared_state


if __name__ == "__main__":
    uvicorn.run("webapp:app", host="127.0.0.1", port=8000)
