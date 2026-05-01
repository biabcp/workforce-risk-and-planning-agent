def answer(q,ctx):
 q=q.lower()
 if 'understaff' in q: return {'answer':f"{ctx['top_gap']} are most understaffed.","supporting_data":ctx,'recommended_action':'Prioritize critical hiring.','risk':'Decision-support only.'}
 if 'budget' in q: return {'answer':'Two departments are over budget in demo data.','supporting_data':ctx,'recommended_action':'Rebalance hiring plan.','risk':'Assumptions-based model.'}
 return {'answer':'I can help with headcount, attrition, hiring priorities, skills gaps, scenarios, and budget impact.','supporting_data':ctx,'recommended_action':'Ask a specific workforce question.','risk':'Decision-support only.'}
