# Student Guide

Start the app with `run.bat` on Windows or `python app.py` after installing requirements. The center of the screen shows Producers → Shared Buffer → Consumers. Green means running, yellow means waiting, and blue/neutral means idle.

Use **Start** to launch real worker threads, **Pause** and **Resume** to control them, **Step** while paused to perform a deterministic engine operation, and **Reset** to cleanly stop workers and restore the initial state. Change producer/consumer counts, buffer capacity, and delays while paused.

Watch EMPTY: available slots and FULL: occupied slots. A producer waits when EMPTY reaches zero; a consumer waits when FULL reaches zero. Ask the optional assistant “Why is producer 2 waiting?” or “Explain the full semaphore.”
