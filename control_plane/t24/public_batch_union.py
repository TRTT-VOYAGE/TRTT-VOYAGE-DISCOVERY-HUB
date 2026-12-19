"""Merge public connection batches deterministically and reject duplicate repositories."""
from collections.abc import Mapping
def union_public_batches(batches):
    if not isinstance(batches,list): raise ValueError("batches must be a list")
    rows={}
    for i,b in enumerate(batches):
        if not isinstance(b,Mapping) or b.get("scope")!="public_non_fork_only": raise ValueError(f"batch {i} is not public-only")
        repos=b.get("repositories")
        if not isinstance(repos,list): raise ValueError(f"batch {i} repositories must be a list")
        for row in repos:
            if not isinstance(row,Mapping): raise ValueError("repository row must be an object")
            name=row.get("full_name")
            if not isinstance(name,str) or name.count("/")!=1: raise ValueError("full_name must be owner/name")
            key=name.casefold()
            if key in rows: raise ValueError(f"duplicate repository across batches: {name}")
            if row.get("visibility")!="public" or row.get("private") is not False: raise ValueError("non-public row rejected")
            rows[key]=dict(row)
    return [rows[k] for k in sorted(rows)]
