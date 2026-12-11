import os
from flask import Flask, jsonify, render_template, request
from dotenv import load_dotenv
from simulation.engine import SimulationEngine
from assistant.service import AssistantService

load_dotenv()
app=Flask(__name__)
engine=SimulationEngine()
assistant=AssistantService(engine)

def ok(data=None): return jsonify({"ok":True,"data":data if data is not None else {}})
def fail(message, code=400): return jsonify({"ok":False,"error":message}), code

@app.get('/')
def index(): return render_template('index.html')
@app.get('/api/status')
def status(): return ok(engine.snapshot())
@app.get('/api/events')
def events(): return ok(engine.events())
@app.post('/api/start')
def start():
    try: engine.start(); return ok(engine.snapshot())
    except ValueError as e: return fail(str(e))
@app.post('/api/pause')
def pause(): engine.pause(); return ok(engine.snapshot())
@app.post('/api/resume')
def resume(): engine.resume(); return ok(engine.snapshot())
@app.post('/api/step')
def step():
    try: engine.step(); return ok(engine.snapshot())
    except ValueError as e: return fail(str(e))
@app.post('/api/reset')
def reset(): engine.reset(); return ok(engine.snapshot())
@app.post('/api/config')
def config():
    payload=request.get_json(silent=True) or {}
    try: return ok(engine.configure(payload))
    except ValueError as e: return fail(str(e))
@app.post('/api/chat')
def chat():
    payload=request.get_json(silent=True) or {}
    message=str(payload.get('message','')).strip()
    if not message: return fail('Message is required.')
    result=assistant.respond(message, payload.get('history', []))
    return jsonify(result), (200 if result.get('ok') else 503)
@app.post('/api/action')
def action():
    payload=request.get_json(silent=True) or {}
    try: return ok(assistant.execute_action(payload.get('action',{})))
    except ValueError as e: return fail(str(e))

@app.after_request
def headers(response):
    response.headers['Cache-Control']='no-store'
    return response

if __name__=='__main__':
    app.run(host='0.0.0.0',port=int(os.getenv('PORT','3000')),debug=False,threaded=True)
