ALLOWED={'pause','resume','reset','start','step','configure'}
def validate(action):
    if not isinstance(action,dict) or action.get('type') not in ALLOWED: raise ValueError('Action is not allowed.')
    if action['type']=='configure':
        params=action.get('params',{})
        if not isinstance(params,dict) or not params: raise ValueError('Configuration parameters are required.')
    return action
