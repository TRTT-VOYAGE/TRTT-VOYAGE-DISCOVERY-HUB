READ_ONLY={"READ_METADATA","READ_FILE","READ_STATUS"}
PROHIBITED={"WRITE_FILE","CREATE_BRANCH","CREATE_PR","DISPATCH_WORKFLOW","MERGE","DEPLOY","DELETE_BRANCH"}
def evaluate_action(action, explicitly_authorized=False):
 if action in READ_ONLY: return {"allowed":True,"reason":"READ_ONLY"}
 if action in PROHIBITED: return {"allowed":False,"reason":"PROHIBITED_BY_DEFAULT"}
 if explicitly_authorized is True: return {"allowed":False,"reason":"SCOPED_AUTHORIZATION_REQUIRED"}
 return {"allowed":False,"reason":"UNKNOWN_ACTION"}
