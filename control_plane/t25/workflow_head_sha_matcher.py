def match_workflow_head_sha(value):
 if not isinstance(value,dict): raise ValueError('input must be object')
 expected=value.get('expected'); actual=value.get('actual')
 valid=lambda x:isinstance(x,str) and len(x) in (40,64) and all(c in '0123456789abcdef' for c in x.lower())
 if not valid(expected) or not valid(actual): raise ValueError('valid commit SHAs required')
 return {'matches':expected.lower()==actual.lower(),'exact_head_verified':expected.lower()==actual.lower()}
