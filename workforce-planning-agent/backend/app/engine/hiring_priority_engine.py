def score(role):
 criticality=25 if role.criticality=='high' else 15
 gap=max(0,role.target_count-role.current_count-role.open_requisitions)
 return min(100,criticality+min(20,gap*5)+20)
