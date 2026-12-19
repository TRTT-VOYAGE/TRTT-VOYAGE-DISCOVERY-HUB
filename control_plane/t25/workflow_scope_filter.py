def filter_authorized_workflows(value):
 allowed={'GUP Spider Web Quality Gates','Master Trigger Partitioner','Child PR SHA Integrity'}
 if not isinstance(value,list) or any(not isinstance(x,str) for x in value): raise ValueError('workflow names must be list')
 return [x for x in value if x in allowed]
