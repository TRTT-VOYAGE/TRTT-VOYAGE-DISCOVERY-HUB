import hashlib,json
def build_audit_event(*,event_id,event_type,observed_at,subject,result,previous_digest=None):
    for key,value in [('event_id',event_id),('event_type',event_type),('observed_at',observed_at),('subject',subject),('result',result)]:
        if not isinstance(value,str) or not value.strip(): raise ValueError(key+' must be non-empty text')
    if previous_digest is not None and (not isinstance(previous_digest,str) or len(previous_digest)!=64): raise ValueError('previous_digest must be SHA-256 hex')
    body={'event_id':event_id,'event_type':event_type,'observed_at':observed_at,'subject':subject,'result':result,'previous_digest':previous_digest}
    raw=json.dumps(body,sort_keys=True,separators=(',',':')).encode()
    body['event_digest']=hashlib.sha256(raw).hexdigest(); body['append_only']=True
    return body
