def normalize_pull_request_state(value):
 if not isinstance(value,dict): raise ValueError('PR state must be object')
 state=value.get('state'); merged=value.get('merged')
 if state not in ('open','closed') or not isinstance(merged,bool): raise ValueError('invalid PR state')
 if merged and state!='closed': raise ValueError('merged PR must be closed')
 return 'MERGED' if merged else ('OPEN' if state=='open' else 'CLOSED_NOT_MERGED')
