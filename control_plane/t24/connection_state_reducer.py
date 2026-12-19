ALLOWED={'NOT_TESTED','METADATA_READ_OK','METADATA_READ_FAILED','STALE_EVIDENCE','OWNER_REVIEW_PENDING'}
def reduce_connection_state(events):
    if not isinstance(events,list): raise ValueError('events must be a list')
    if not events: return {'state':'NOT_TESTED','event_count':0}
    for event in events:
        if not isinstance(event,dict) or event.get('state') not in ALLOWED: raise ValueError('unsupported connection event')
    ordered=sorted(events,key=lambda e:(e.get('observed_at',''),e['state']))
    latest=ordered[-1]
    return {'state':latest['state'],'event_count':len(events),'latest_observed_at':latest.get('observed_at')}
