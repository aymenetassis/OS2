# Architecture

`app.py` owns Flask routes and delegates all state changes to `SimulationEngine`. `simulation/engine.py` owns worker lifecycle, the bounded `deque`, statistics, events, and snapshots. `simulation/synchronization.py` wraps `threading.Semaphore` with a locked diagnostic count so displayed semaphore values are safe snapshots. Producers acquire `empty`, enter `mutex`, insert, release `mutex`, then release `full`; consumers use the mirror order.

The browser polls `/api/status` and `/api/events` without reloads. Frontend animations are derived from confirmed backend state. `assistant/service.py` sends context to Gemini only on chat requests and exposes a strict allowlist for action execution. Arbitrary code is never accepted.
