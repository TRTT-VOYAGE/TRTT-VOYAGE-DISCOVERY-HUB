def classify_api_error(value):
 mapping={401:'AUTH_REQUIRED',403:'PERMISSION_DENIED',404:'NOT_FOUND',409:'CONFLICT',422:'INVALID_REQUEST',429:'RATE_LIMITED'}
 if isinstance(value,bool) or not isinstance(value,int) or value<100 or value>599: raise ValueError('invalid HTTP status')
 return mapping.get(value,'SERVER_ERROR' if value>=500 else 'HTTP_ERROR')
