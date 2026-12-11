# ProcessFlow Technical Report

![ProcessFlow logo](static/images/processflow-logo.svg)

**Project:** ProcessFlow — Interactive Operating Systems Synchronization Simulator with an Integrated AI Assistant  
**Student / Group / University:** [To be completed]

## 1. Introduction
ProcessFlow is an educational web application that makes concurrency visible through a live Producer–Consumer simulation.

## 2. Problem and objectives
The bounded-buffer problem requires producers and consumers to share a finite resource without overflow, underflow, races, or deadlock. Objectives are to implement correct synchronization, expose state visually, and provide a safe optional AI tutor.

## 3. Synchronization model
The engine uses Python threads, a counting `empty` semaphore for free slots, a counting `full` semaphore for occupied slots, and a mutex protecting the critical section. Producers wait on `empty`, acquire the mutex, append a unique item, release the mutex, and signal `full`. Consumers wait on `full`, acquire the mutex, remove an item, release the mutex, and signal `empty`.

## 4. Architecture and implementation
Flask provides JSON endpoints. A thread-safe engine snapshot is polled by the browser. Worker lifecycle is controlled by stop and pause events. Configuration changes are rejected while running and rebuild synchronization primitives only after a safe reset.

## 5. User interface
The dark interface centers the flow Producers → Shared Buffer → Consumers. State colors communicate running, waiting, and idle states. Telemetry, semaphore values, and an event stream support classroom demonstrations.

## 6. AI assistant
The optional assistant uses one Gemini cloud model through the Flask backend. The API key is read from environment variables only. The backend supplies current simulation context and validates any requested action against an allowlist; the simulator remains functional when Gemini is absent.

## 7. Testing and results
The included pytest suite covers bounds, production/consumption, reset cleanup, configuration validation, Flask controls, and assistant action validation. Run `pytest -q` to reproduce results; the delivery package includes the generated test result file.

## 8. Limitations
Gemini requires a user-provided key and network access. The browser uses lightweight polling rather than WebSockets. These choices keep installation simple for a university demonstration.

## 9. Conclusion
ProcessFlow combines a correct classical synchronization implementation with an observable interface and an optional educational assistant.
