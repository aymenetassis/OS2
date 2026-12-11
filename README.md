# ProcessFlow

**ProcessFlow — Interactive Operating Systems Synchronization Simulator with an Integrated AI Assistant** is a Flask + vanilla JavaScript teaching tool for the classical Producer–Consumer problem.

## Features

- Real Python producer and consumer threads.
- Bounded buffer protected by `empty`, `full`, and mutex synchronization.
- Live state cards, buffer slots, telemetry, synchronization panel, and event stream.
- Start, pause, resume, step, reset, and validated configuration controls.
- Optional single-provider Google Gemini assistant; the simulator never depends on the API key.
- Windows `run.bat`, Codespaces-compatible host/port, pytest suite, and technical report.

## Run on Windows

Install Python 3.10+ and extract the ZIP. Double-click `run.bat`. It creates `venv`, installs dependencies, creates `.env` from `.env.example`, and opens `http://127.0.0.1:3000`.

Manual: `python -m venv venv`, `venv\Scripts\activate`, `pip install -r requirements.txt`, `copy .env.example .env`, `python app.py`.

## Gemini (optional)

Set `GEMINI_API_KEY` and optionally `GEMINI_MODEL` in `.env`. Never commit `.env`. Without a key, the simulation remains fully usable and the assistant reports a clear configuration message.

## Codespaces

Run `pip install -r requirements.txt && python app.py`. The app binds to `0.0.0.0:3000`; forward port 3000.

## Testing

Run `pytest -q`. Tests mock no paid Gemini calls and verify the actual engine and Flask endpoints.
