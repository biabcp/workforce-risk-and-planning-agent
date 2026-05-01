def staffing_band(p):
 return 'Healthy' if p>=0.9 else 'Watch' if p>=0.75 else 'At Risk' if p>=0.6 else 'Critical'

def summary(depts):
 c=sum(d.current_headcount for d in depts);a=sum(d.approved_headcount for d in depts);t=sum(d.target_headcount for d in depts);o=sum(d.open_requisitions for d in depts)
 gap=t-c-o
 return {"current_headcount":c,"approved_headcount":a,"target_headcount":t,"open_requisitions":o,"headcount_gap":gap,"workforce_health_score":round(c/t,2)}
