import hashlib,json
def verify_audit_chain(events):
    if not isinstance(events,list): raise ValueError('events must be a list')
    previous=None; failures=[]
    for index,event in enumerate(events):
        if not isinstance(event,dict): failures.append(index); continue
        digest=event.get('event_digest'); body={k:v for k,v in event.items() if k not in ('event_digest','append_only')}
        expected_prev=event.get('previous_digest')
        raw=json.dumps(body,sort_keys=True,separators=(',',':')).encode()
        calculated=hashlib.sha256(raw).hexdigest()
        if expected_prev!=previous or digest!=calculated: failures.append(index)
        previous=digest
    return {'valid':not failures,'events':len(events),'invalid_indexes':failures,'authenticity_proven':False}
