# Fake News Detection API

## Base URL

```
http://127.0.0.1:5000
```

---

# Home

GET

```
/
```

Returns

HTML Homepage

---

# Health

GET

```
/health
```

Response

```json
{
    "status":"running",
    "model_loaded":true
}
```

---

# About

GET

```
/about
```

Response

```json
{
    "Project":"Fake News Detection AI",
    "Version":"2.0",
    "Framework":"Flask"
}
```

---

# Predict

POST

```
/predict
```

Body

```json
{
    "text":"News Article..."
}
```

Success

```json
{
    "prediction":"Real",
    "confidence":96.45,
    "language":"English",
    "category":"Politics",
    "risk":"Low"
}
```

---

# Errors

400

```json
{
    "message":"Please enter article text."
}
```

404

```json
{
    "message":"Page not found."
}
```

500

```json
{
    "message":"Internal server error."
}
```

---

# Supported Languages

- English
- Hindi (detection only unless a Hindi model is added)

---

# HTTP Status Codes

|Code|Meaning|
|----|-------|
|200|Success|
|400|Bad Request|
|404|Not Found|
|500|Server Error|