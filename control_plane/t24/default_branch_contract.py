import re
_BRANCH=re.compile(r'^[A-Za-z0-9][A-Za-z0-9._/-]{0,99}$')
def validate_default_branch(value):
    if not isinstance(value,str) or _BRANCH.fullmatch(value) is None: raise ValueError('default branch must be a normalized branch name')
    if '..' in value or value.endswith('/') or '//' in value: raise ValueError('default branch path is not normalized')
    return {'default_branch':value,'valid':True}
