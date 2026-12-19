"""Compose validated public graph, readiness and connection sections into one envelope."""
import hashlib, json
from collections.abc import Mapping

def build_snapshot_envelope(*, graph, readiness, connection, observed_at):
    for name, value in (("graph", graph), ("readiness", readiness), ("connection", connection)):
        if not isinstance(value, Mapping): raise ValueError(f"{name} must be an object")
        if value.get("public_lane_only") is not True: raise ValueError(f"{name} must be public-lane only")
    if not isinstance(observed_at, str) or not observed_at.endswith("Z"): raise ValueError("observed_at must be UTC ISO text")
    body={"schema_version":"1.0.0","mode":"OFFLINE_PLAN_ONLY","observed_at":observed_at,
          "public_lane_only":True,"graph":dict(graph),"readiness":dict(readiness),"connection":dict(connection)}
    raw=json.dumps(body,sort_keys=True,separators=(",",":"),ensure_ascii=False).encode()
    body["fingerprint"]={"algorithm":"SHA-256","digest":hashlib.sha256(raw).hexdigest(),"authenticity_proof":False}
    return body
