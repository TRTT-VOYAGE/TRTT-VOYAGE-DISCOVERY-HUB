"""Validate read-only public repository metadata batch records."""
from collections.abc import Mapping
_REQUIRED=("full_name","repository_id","visibility","private","fork","archived","default_branch","latest_commit_sha","latest_commit_at")
def validate_metadata_batch(batch):
    if not isinstance(batch,Mapping) or batch.get("scope")!="public_non_fork_only": raise ValueError("public batch scope required")
    rows=batch.get("repositories")
    if not isinstance(rows,list) or not rows: raise ValueError("repositories must be non-empty")
    seen=set(); accepted=[]
    for i,row in enumerate(rows):
        if not isinstance(row,Mapping): raise ValueError(f"repositories[{i}] must be an object")
        missing=[k for k in _REQUIRED if k not in row]
        if missing: raise ValueError(f"repositories[{i}] missing {','.join(missing)}")
        name=row["full_name"]
        if not isinstance(name,str) or name.count("/")!=1: raise ValueError("invalid full_name")
        if name.casefold() in seen: raise ValueError("duplicate repository")
        seen.add(name.casefold())
        if row["visibility"]!="public" or row["private"] is not False or row["fork"] is not False: raise ValueError("only public non-forks accepted")
        if isinstance(row["repository_id"],bool) or not isinstance(row["repository_id"],int) or row["repository_id"]<1: raise ValueError("invalid repository_id")
        if not isinstance(row["default_branch"],str) or not row["default_branch"]: raise ValueError("default_branch required")
        if not isinstance(row["latest_commit_sha"],str) or len(row["latest_commit_sha"]) not in (40,64): raise ValueError("invalid latest_commit_sha")
        accepted.append(dict(row))
    return sorted(accepted,key=lambda x:x["full_name"].casefold())
