"""
config.py – Starter Template
Liest Secrets lokal aus .env, produktiv aus Google Secret Manager.
GCP_PROJECT_ID muss als Umgebungsvariable gesetzt sein (Cloud Run injiziert das automatisch).
"""

import os
from dotenv import load_dotenv

# Lokal: .env laden (produktiv ignoriert, da keine .env vorhanden)
load_dotenv()


def get_secret(name: str) -> str:
    """
    Liest einen Secret-Wert.
    Lokal: aus .env Datei.
    Produktiv (Cloud Run): aus Google Secret Manager.
    """
    # Lokal: .env vorhanden
    val = os.getenv(name)
    if val:
        return val

    # Produktiv: Google Secret Manager
    try:
        from google.cloud import secretmanager
        project_id = os.getenv("GCP_PROJECT_ID")
        if not project_id:
            raise ValueError("GCP_PROJECT_ID nicht gesetzt.")
        client = secretmanager.SecretManagerServiceClient()
        path = f"projects/{project_id}/secrets/{name}/versions/latest"
        response = client.access_secret_version(name=path)
        return response.payload.data.decode("utf-8")
    except Exception as e:
        raise RuntimeError(
            f"Secret '{name}' konnte nicht geladen werden: {e}\n"
            f"Lokal: .env Datei prüfen. Produktiv: Secret Manager und GCP_PROJECT_ID prüfen."
        )


# --- Konfigurationswerte ---
# Hier alle benötigten Keys für dieses Tool laden.
# Namen müssen exakt mit Secret Manager und .env übereinstimmen.
# Beispiel:
# CLAUDE_API_KEY = get_secret("TOOLNAME_CLAUDE_API_KEY")
