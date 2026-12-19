def validate_pagination_cursor(value):
 if value is None: return {'cursor':None,'first_page':True}
 if not isinstance(value,str) or not value.strip() or len(value)>2048 or any(ord(c)<32 for c in value): raise ValueError('invalid pagination cursor')
 return {'cursor':value,'first_page':False}
