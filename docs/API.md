# API Reference

Base URL (local): `http://127.0.0.1:5001`. No authentication.

## `GET /api/rfv`

Search NHAMCS reason-for-visit (symptom) codes.

| Parameter | Type | Description |
|---|---|---|
| `q` | string, optional | Free-text query. Without `q` the full list is returned |

Returns at most 12 matches when `q` is given.

```bash
curl "http://127.0.0.1:5001/api/rfv?q=chest"
```
```json
{
  "results": [
    {
      "code": "1475.0",
      "description": "Congestion in chest",
      "group": "Symptoms Referable to the Respiratory System",
      "also": ["Lung congestion", "Chest cold"]
    }
  ]
}
```

## `POST /`

Runs both models. Send `application/x-www-form-urlencoded` form data. The response is the rendered HTML console with results (this is a server-rendered app, not a JSON API).

| Field | Type | Range / values | Default |
|---|---|---|---|
| `AGE` | integer | 0–120 | 35 |
| `TEMPF` | number | 80–115 | 98.6 |
| `PULSE` | number | 0–300 | 85 |
| `RESPR` | number | 0–150 | 18 |
| `BPSYS` | number | 0–300 | 120 |
| `BPDIAS` | number | 0–200 | 80 |
| `POPCT` | number | 0–100 | 98 |
| `PAINSCALE` | number | 0–10 | 0 |
| `ASTHMA`, `CANCER`, `CEBVD` | integer | 0 or 1 | 0 |
| `SEX` | string | `Male`, `Female` | Male |
| `ARREMS` | string | `1`, `2` | 2 |
| `EPISODE` | string | `1`, `2` | 1 |
| `INJURY` | string | `0`, `1`, `2` | 0 |
| `RFV1`, `RFV2`, `RFV3` | string | NHAMCS code such as `1475.0`, or empty | empty |

`CEBVD`, `EPISODE`, `RFV2` and `RFV3` are validated but not used by the current models (see [Architecture](ARCHITECTURE.md)). Features the form does not collect (for example hypertension, race/ethnicity, payer) are imputed with typical values.

Invalid values produce error messages in the page and no prediction.

```bash
curl -X POST http://127.0.0.1:5001/ \
  -d AGE=60 -d SEX=Male -d TEMPF=98.6 -d PULSE=120 -d RESPR=22 \
  -d BPSYS=100 -d BPDIAS=70 -d POPCT=92 -d PAINSCALE=7 \
  -d ASTHMA=0 -d CANCER=0 -d CEBVD=0 -d ARREMS=1 -d EPISODE=1 -d INJURY=0 \
  -d RFV1=10050.0
```

## Page routes

| Route | Method | Description |
|---|---|---|
| `/` | GET, POST | Triage console |
| `/dashboard` | GET | Dataset analytics |
| `/performance` | GET | Model metrics and confusion matrices |

## Errors

- Unknown routes return `404`.
- If model files are missing, the console shows a message instead of predictions.
