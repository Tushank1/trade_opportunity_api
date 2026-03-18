# 🚀 Trade Opportunity API

A FastAPI-based backend that analyzes Indian market sectors and generates AI-powered trade opportunity reports using real-time news and LLM insights.

---

## 📌 Features

* 📊 Sector-based market analysis (India-focused)
* 📰 Real-time news fetching (Google News RSS)
* 🤖 AI-generated structured reports (Gemini API)
* 🔐 JWT Authentication (protected endpoint)
* ⚡ Async FastAPI architecture
* 🚦 Rate limiting per user
* 🧾 Session tracking for each analysis request

---

## 🏗️ Project Structure

```
project-root/
│
├── app/
│   ├── api/
│   │   └── analytics.py
│   ├── config/
│   ├── core/
│   ├── middleware/
│   ├── schema/
│   ├── services/
│   ├── storage/
│   ├── main.py
│
├── .env
├── .env.example
├── requirements.txt
```

---

## ⚙️ Installation

```bash
git clone https://github.com/Tushank1/trade_opportunity_api.git
cd trade_opportunity_api

python -m venv env
env\Scripts\activate

pip install -r requirements.txt
```

---

## 🔐 Environment Variables

Create a `.env` file:

```env
GEMINI_API_KEY=your_api_key
GEMINI_MODEL=gemini-1.5-flash
SECRET_KEY=your_secret
ALGORITHM=HS256
```

---

## ▶️ Run Server

```bash
uvicorn app.main:app --reload
```

---

## 📖 API Docs

```
http://127.0.0.1:8000/docs
```

---

# 📊 Analytics API

## 🔍 Analyze Sector

### Endpoint

```
GET /api/analyze/{sector}
```

---

## 🔐 Authentication

* Requires JWT token
* Pass in header:

```
Authorization: Bearer <access_token>
```

---

## 📥 Path Parameter

| Parameter | Type   | Description                                                       |
| --------- | ------ | ----------------------------------------------------------------- |
| sector    | string | Sector name (e.g. `technology`, `pharmaceuticals`, `agriculture`) |

---

## ⚙️ What This API Does

1. Validates sector input using Pydantic
2. Applies rate limiting per user
3. Tracks request session (UUID-based)
4. Fetches latest news from Google News RSS
5. Sends data to Gemini API for AI analysis
6. Returns a structured markdown report

---

## 📤 Example Request

```
GET /api/analyze/technology
Authorization: Bearer <token>
```

---

## 📦 Example Response

```json
{
  "sector": "technology",
  "generated_at": "2026-03-18T18:30:00.123Z",
  "report": "## 📰 Recent Market Trends\n...\n## 💡 Trade Opportunities\n...",
  "session_id": "a1b2c3d4-5678-90ab-cdef-1234567890ab"
}
```

---

## 🧾 Response Fields

| Field        | Type   | Description                        |
| ------------ | ------ | ---------------------------------- |
| sector       | string | Requested sector                   |
| generated_at | string | ISO timestamp of report generation |
| report       | string | AI-generated markdown report       |
| session_id   | string | Unique session ID for tracking     |

---

## 📰 News Data Source

* Google News RSS (India-specific query)
* Fetches top 10 recent headlines
* Fallback: `"No recent news data available."`

---

## 🤖 AI Report Generation

* Powered by Google Gemini API
* Uses sector + latest news as context
* Generates structured markdown report including:

  * 📰 Market Trends
  * 📈 Growth Opportunities
  * ⚠️ Risks & Challenges
  * 💡 Trade Opportunities
  * 🧠 Final Insight

---

## ⚠️ Error Handling

### 401 Unauthorized

```json
{
  "detail": "Not authenticated"
}
```

### 429 Too Many Requests

```json
{
  "detail": "Rate limit exceeded"
}
```

### 502 External API Error

```json
{
  "detail": "Gemini API returned error"
}
```

### 500 Internal Server Error

```json
{
  "detail": "Something went wrong"
}
```

---

## 🚦 Rate Limiting

* Applied per user:

```
analyze:{username}
```

---

## 🧾 Session Tracking

Each request creates a session:

```json
{
  "username": "user1",
  "sector": "technology",
  "created_at": "timestamp"
}
```

---

## 👨‍💻 Author

**Tushank Bhardwaj**
GitHub: https://github.com/Tushank1

---

## 📜 License

MIT License
