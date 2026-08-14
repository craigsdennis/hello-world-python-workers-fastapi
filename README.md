# Hello World Python Worker

[<img src="https://img.youtube.com/vi/cB9QzDCs6RQ/0.jpg">](https://youtu.be/cB9QzDCs6RQ "Run Python on Cloudflare's planetary network")

A minimal Cloudflare Worker built with **FastAPI** and Python. It greets you. That's it. No spam.

## What it does

`GET /api/hello` returns a friendly JSON greeting.

## Usage

### Default greeting

```bash
curl https://<your-worker>.workers.dev/api/hello
```

```json
{"greeting": "Hello, World!"}
```

### Personalized greeting

```bash
curl "https://<your-worker>.workers.dev/api/hello?name=Mr.%20Darling"
```

```json
{"greeting": "Hello, Mr. Darling!"}
```

> **Monty Python trivia:** In the [Silly Doctor sketch](https://montypython.fandom.com/wiki/Silly_Doctor_sketch) from "Archaeology Today," Dr. Watson tells the doctor to "just call me darling." The doctor promptly replies: "Hello, Mr. Darling." Watson angrily corrects him, so the doctor tries again: "Dr. Darling." A referee whistle blows and the sketch is abandoned.

## Local development

```bash
npm run dev
```

Or:

```bash
uv run pywrangler dev
```

## Deploy

```bash
npm run deploy
```

Or:

```bash
uv run pywrangler deploy
```

## Tech stack

- [Cloudflare Workers](https://workers.cloudflare.com/)
- [Python Workers](https://developers.cloudflare.com/workers/languages/python/)
- [FastAPI](https://fastapi.tiangolo.com/)
