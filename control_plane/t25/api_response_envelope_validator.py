def validate_api_response_envelope(value):
 if not isinstance(value,dict): raise ValueError('response must be object')
 if not isinstance(value.get('status_code'),int) or isinstance(value.get('status_code'),bool): raise ValueError('status_code required')
 if not isinstance(value.get('headers',{}),dict): raise ValueError('headers must be object')
 if 'body' not in value: raise ValueError('body field required')
 return {'valid':True,'status_code':value['status_code']}
