import os, requests
from .actions import validate
class AssistantService:
    def __init__(self,engine): self.engine=engine
    def _prompt(self,message,history):
        context=self.engine.snapshot()
        return f"You are the ProcessFlow educational assistant. Answer naturally and accurately. Current simulation context (do not invent beyond it): {context}. User message: {message}. Return JSON only if the user explicitly requests a simulation control; schema {{\"reply\":\"...\",\"action\":{{\"type\":...}} or null}}. Otherwise answer normally."
    def respond(self,message,history):
        key=os.getenv('GEMINI_API_KEY','').strip(); model=os.getenv('GEMINI_MODEL','gemini-2.0-flash')
        if not key: return {'ok':False,'error':'Gemini is not configured. Add GEMINI_API_KEY to .env to enable the assistant; the simulator remains fully available.'}
        try:
            r=requests.post(f'https://generativelanguage.googleapis.com/v1beta/models/{model}:generateContent',params={'key':key},json={'contents':[{'role':'user','parts':[{'text':self._prompt(message,history[-8:])}]}]},timeout=20)
            r.raise_for_status(); text=r.json()['candidates'][0]['content']['parts'][0]['text']; return {'ok':True,'reply':text,'action':None}
        except Exception: return {'ok':False,'error':'Gemini is temporarily unavailable. Check the model name, API key, quota, and network connection.'}
    def execute_action(self,action):
        action=validate(action); typ=action['type']
        if typ=='start': self.engine.start()
        elif typ=='pause': self.engine.pause()
        elif typ=='resume': self.engine.resume()
        elif typ=='reset': self.engine.reset()
        elif typ=='step': self.engine.step()
        elif typ=='configure': self.engine.configure(action['params'])
        return {'message':f'Action {typ} confirmed by the simulation engine.','snapshot':self.engine.snapshot()}
