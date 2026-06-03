# GateBot AI MVP

GateBot AI is a Telegram-first assistant backend built with FastAPI. This MVP keeps the scope deliberately tight:

- Telegram webhook ingestion
- Groq-powered LLM replies
- Normalized response caching to reduce repeated calls
- Clean service boundaries for later prompt optimization work

## Why this is a strong MVP

This version already demonstrates product thinking and backend engineering fundamentals that are resume-worthy:

- event-driven API design with FastAPI
- third-party integration with Telegram and Groq APIs
- latency and cost optimization via response caching
- testable architecture with clear service abstractions

## Project structure

```text
app/
  config.py
  dependencies.py
  main.py
  schemas.py
  services/
    bot.py
    cache.py
    llm.py
    telegram.py
tests/
```

## Quickstart

1. Create a virtual environment and install dependencies.
2. Copy `.env.example` to `.env` and fill in your secrets.
   Get your Groq key from `https://console.groq.com/keys` and set `GROQ_API_KEY`.
3. Run the API:

```bash
uvicorn app.main:app --reload
```

4. Expose your local server with a tunnel such as ngrok.
5. Set your Telegram webhook to:

```text
https://<your-public-url>/webhooks/telegram
```

Include the same `TELEGRAM_WEBHOOK_SECRET` when configuring Telegram's secret token.

## Endpoints

- `GET /health` returns service status.
- `POST /webhooks/telegram` receives Telegram updates, checks the response cache, calls Groq on cache miss, and sends the reply back to Telegram.

## Next steps

- persist cache entries in Redis or Postgres
- add local embeddings for true semantic caching without paid embedding APIs
- add prompt versioning and offline evaluation
- add conversation memory and user analytics
- introduce background jobs and observability
