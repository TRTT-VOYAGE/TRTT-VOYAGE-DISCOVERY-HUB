"""Classify repository activity from supplied public GitHub metadata snapshots."""
from datetime import datetime,timedelta,timezone
def _parse(value):
 if not isinstance(value,str):raise ValueError("timestamp must be ISO-8601 text")
 dt=datetime.fromisoformat(value.replace("Z","+00:00"))
 if dt.tzinfo is None:raise ValueError("timestamp must include timezone")
 return dt.astimezone(timezone.utc)
def classify_public_repository(record,observed_at,stale_after_days=90):
 if not isinstance(record,dict):raise ValueError("record must be an object")
 if record.get("visibility")!="public" or record.get("fork") is not False:raise ValueError("only public non-fork repositories are eligible")
 if not isinstance(record.get("full_name"),str) or "/" not in record["full_name"]:raise ValueError("full_name must be owner/name")
 if not isinstance(record.get("archived"),bool):raise ValueError("archived must be boolean")
 observed=_parse(observed_at)
 if isinstance(stale_after_days,bool) or not isinstance(stale_after_days,int) or stale_after_days<0:raise ValueError("stale_after_days must be non-negative integer")
 status="ARCHIVED" if record["archived"] else ("ACTIVE" if _parse(record.get("pushed_at"))>=observed-timedelta(days=stale_after_days) else "STALE")
 return {"full_name":record["full_name"],"status":status,"observed_at":observed.isoformat(),"stale_after_days":stale_after_days}
