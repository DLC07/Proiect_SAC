# Proiect SAC - Reverse Proxy API Gateway : Lupei Dacian SISC

Acest proiect implementează un reverse proxy (API Gateway) folosind FastAPI, care aplică mai multe mecanisme de securitate în fața unui backend REST.

## Funcționalități principale

* Reverse proxy și forwarding de request-uri
* Autentificare bazată pe JWT
* Autorizare pe roluri (RBAC)
* Rate limiting global și per endpoint
* Validare și sanitizare input
* Logging standard și security logging
* Tratarea erorilor de comunicație cu backend-ul

---

## Arhitectură

```text
Client (Postman)
        |
        v
Reverse Proxy (FastAPI)
        |
        v
Backend API (FastAPI)
```

---

## Structura proiectului

```text
reverse-proxy-project/
│
├── Proxy_app/
│   ├── main.py
│   ├── config.py
│   ├── models.py
│   ├── forwarder.py
│   ├── auth.py
│   ├── rate_limiter.py
│   ├── sanitizer.py
│   └── logger.py
│
├── Backend_app/
│   ├── main.py
│   ├── models.py
│   └── data.py
│
└── README.md
```

---

## Cerințe

* Python 3.10 sau mai nou
* pip

---

## Instalare

Clonează repository-ul:

```bash
git clone https://github.com/DLC07/Proiect_SAC.git
```


Instalează dependențele:

```bash
pip install fastapi uvicorn httpx python-jose pydantic
```

---

## Rulare proiect

Backend-ul și proxy-ul trebuie rulate separat în două terminale separate.

### Backend API

```bash
uvicorn Backend_app.main:app --reload --port 9000
```

### Reverse Proxy

```bash
uvicorn Proxy_app.main:app --reload --port 8000
```

---

## Testare

Toate request-urile trebuie trimise către:

```text
http://127.0.0.1:8000
```

---


### Generare token

Exemplu în Postman:

Method: POST
URL: http://127.0.0.1:8000/token (Nu este nevoie de body sau headers speciale)

Răspuns:
```
{
  "access_token": "<TOKEN_JWT>",
  "token_type": "bearer",
  "role": "admin"
}
```
Copiază valoarea din access_token.

### Utilizare token în request-uri

Pentru endpoint-urile protejate, token-ul trebuie trimis în header-ul Authorization.


În Postman:

```
Key: Authorization
Value: Bearer <TOKENUL_JWT>
```

Exemplu:

```
Authorization: Bearer <TOKEN_JWT>
```

### Get Products (necesită JWT)

```http
GET /api/products
Authorization: Bearer <TOKEN>
```

---

### Create Order (doar pentru rol admin)

```http
POST /api/orders
Authorization: Bearer <TOKEN>
Content-Type: application/json
```

Body:

```json
{
  "product_id": 1,
  "quantity": 2,
  "note": "Livrare rapida"
}
```

---

### Health Check (public) - testare status API

```http
GET /api/health
```

---

## Autentificare și autorizare

Token-ul JWT conține:

```json
{
  "sub": "test_user",
  "role": "admin"
}
```

Accesul este controlat astfel:

| Endpoint      | Necesită JWT | Rol necesar |
|---------------|--------------|-------------|
| /api/health   | Nu           | -           |
| /api/products | Da           | user        |
| /api/orders   | Da           | admin       |

---

## Rate limiting

Reguli implementate:

```text
/token        → 3 request-uri / 60 secunde
/api/orders   → 5 request-uri / 60 secunde
/api/products → 10 request-uri / 60 secunde
/api/health   → 20 request-uri / 60 secunde
```

---

## Validare și sanitizare input

* Validare realizată cu Pydantic
* Sanitizare pentru câmpuri text (ex: note)
* Blocare input suspect:

  * script injection
  * pattern-uri similare SQL injection

---

## Security logging

Sunt logate următoarele evenimente:

* token JWT invalid sau expirat
* lipsă header Authorization
* depășire rate limit
* acces refuzat pentru roluri neautorizate
* input suspect detectat

Exemplu:

```text
[SECURITY] Rate limit exceeded | ip=127.0.0.1 | path=/token
[SECURITY] Invalid or expired token
[SECURITY] Admin access denied | user=test_user | role=user
```

---

## Tratarea erorilor

Proxy-ul gestionează următoarele situații:

| Situație               | Cod HTTP |
|------------------------|----------|
| Backend indisponibil   | 503      |
| Timeout backend        | 504      |
| Eroare request backend | 502      |

---

## Exemple de comportament

* fără JWT → 401 Unauthorized
* JWT invalid → 401 Unauthorized
* rol nepermis → 403 Forbidden
* rate limit depășit → 429 Too Many Requests
* input invalid → 400 / 422

---

## Scopul proiectului

Proiectul simulează un API Gateway securizat, utilizat pentru:

* protecția API-urilor
* controlul accesului
* limitarea traficului
* filtrarea cererilor

Este relevant pentru aplicații reale precum platforme de e-commerce

---