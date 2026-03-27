# Tool Name

> Kurze Beschreibung: Was macht dieses Tool in einem Satz?

**Zugänglichkeitsstufe:** A / B / C (zutreffendes behalten)
**Fachbereich:** SEO / Ads / MarTech / Data / PM / Social
**Owner:** Name

---

## Was macht dieses Tool?

Beschreibung in 2-3 Sätzen. Welches manuelle Problem löst es?

## Inputs

- `parameter_1`: Beschreibung, Typ, Pflicht/Optional
- `parameter_2`: Beschreibung, Typ, Pflicht/Optional

## Outputs

- Beschreibung des Ergebnisses (Datei, API-Response, OneNote-Eintrag, etc.)

## Nutzung

**Via Tool Hub / Webhook:**
URL: `https://tool-name-xyz.run.app/run`

Beispiel-Request:
```json
{
  "parameter_1": "wert"
}
```

**Lokal (Entwicklung):**
```bash
cd tools/tool-name
python -m venv .venv
source .venv/Scripts/Activate.ps1  # Windows
pip install -r requirements.txt
uvicorn src.main:app --reload
```

## Benötigte Keys

Siehe `.env.example` – alle Keys müssen lokal in `.env` oder produktiv im Google Secret Manager hinterlegt sein.

## Bekannte Limitierungen

- Limitierung 1
- Limitierung 2
