import re
_PATTERN=re.compile(r'^[A-Za-z0-9_.-]+/[A-Za-z0-9_.-]+$')
def normalize_repository_identity(value):
    if not isinstance(value,str): raise ValueError('repository identity must be text')
    text=value.strip()
    if _PATTERN.fullmatch(text) is None: raise ValueError('repository identity must be owner/name')
    owner,name=text.split('/',1)
    return {'canonical':owner.lower()+'/'+name.lower(),'display':owner+'/'+name}
