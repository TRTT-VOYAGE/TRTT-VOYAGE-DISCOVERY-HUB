"""Separate documentary references from technically evidenced dependencies."""
TECHNICAL={"IMPORT","API_CLIENT","WORKFLOW_CALL","PACKAGE_MANIFEST","DEPLOYMENT_CONFIG"}
DOCUMENTARY={"README_LINK","STATIC_DIRECTORY","PORTFOLIO_ENTRY","GOVERNANCE_CONTRACT"}
def classify_dependency_evidence(record):
 if not isinstance(record,dict):raise ValueError("evidence record must be an object")
 source,target,kind,locator=(record.get(k) for k in ("source_repository","target_repository","evidence_kind","locator"))
 if not all(isinstance(v,str) and v.strip() for v in (source,target,locator)):raise ValueError("source, target and locator are required")
 if source==target:raise ValueError("self-reference is not a cross-repository dependency")
 if kind not in TECHNICAL|DOCUMENTARY:raise ValueError("unsupported evidence_kind")
 technical=kind in TECHNICAL
 return {"source_repository":source,"target_repository":target,"evidence_kind":kind,"classification":"TECHNICAL_CANDIDATE" if technical else "DOCUMENTARY_REFERENCE","dependency_confirmed":False,"requires_independent_validation":technical,"locator":locator}
