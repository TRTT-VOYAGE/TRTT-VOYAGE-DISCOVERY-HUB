import re
_HEX=re.compile(r'^[0-9a-fA-F]{40}([0-9a-fA-F]{24})?$')
def normalize_commit_sha(value):
    if not isinstance(value,str) or _HEX.fullmatch(value) is None: raise ValueError('commit SHA must be 40 or 64 hexadecimal characters')
    return value.lower()
