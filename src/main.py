"""
main.py – Starter Template
FastAPI-Grundgerüst für ein Cloud Run Tool.
Ersetze den Inhalt des /run Endpunkts mit der eigentlichen Tool-Logik.
"""

import logging
from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
from config import get_secret

# Logging einrichten
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

app = FastAPI(title="Tool Name", version="0.1.0")


# --- Request / Response Modelle ---
class RunRequest(BaseModel):
    # Eingabe-Parameter des Tools hier definieren
    # Beispiel:
    # text: str
    pass


class RunResponse(BaseModel):
    status: str
    result: str = ""
    error: str = ""


# --- Health Check ---
@app.get("/health")
def health():
    """Wird von Cloud Run zur Verfügbarkeitsprüfung genutzt."""
    return {"status": "ok"}


# --- Hauptendpunkt ---
@app.post("/run", response_model=RunResponse)
def run(request: RunRequest):
    """
    Hauptlogik des Tools.
    Ersetze den Inhalt mit der eigentlichen Implementierung.
    """
    try:
        logger.info("Tool gestartet")

        # Secrets laden (Beispiel – nur laden was tatsächlich benötigt wird)
        # api_key = get_secret("TOOLNAME_CLAUDE_API_KEY")

        # --- Tool-Logik hier ---
        result = "Ergebnis hier einfügen"
        # ----------------------

        logger.info("Tool erfolgreich abgeschlossen")
        return RunResponse(status="success", result=result)

    except Exception as e:
        logger.error(f"Fehler: {e}")
        raise HTTPException(status_code=500, detail=str(e))
