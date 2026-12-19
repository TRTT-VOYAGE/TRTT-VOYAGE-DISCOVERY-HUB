def classify_http_status(value):
 if isinstance(value,bool) or not isinstance(value,int) or value<100 or value>599: raise ValueError('invalid HTTP status')
 return 'SUCCESS' if 200<=value<300 else ('REDIRECT' if 300<=value<400 else ('CLIENT_ERROR' if 400<=value<500 else 'SERVER_ERROR'))
