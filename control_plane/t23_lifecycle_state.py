TRANSITIONS={"DRAFT":{"ACTIVE","RETIRED"},"ACTIVE":{"PAUSED","RETIRED"},"PAUSED":{"ACTIVE","RETIRED"},"RETIRED":set()}
def transition(current, target):
 if current not in TRANSITIONS or target not in TRANSITIONS: raise ValueError("unknown lifecycle state")
 if target not in TRANSITIONS[current]: raise ValueError("transition not permitted")
 return target
