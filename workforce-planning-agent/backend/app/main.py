from fastapi import FastAPI,Depends
from sqlalchemy.orm import Session
from .database import Base,engine,SessionLocal
from .models import *
from .seed_data import seed
from .engine.headcount_engine import summary
from .engine.hiring_priority_engine import score
from .engine.workforce_advisor_engine import answer
from .schemas import AdvisorQuery
app=FastAPI(title='workforce-planning-agent')
Base.metadata.create_all(bind=engine);seed()
def db():
 d=SessionLocal();
 try: yield d
 finally: d.close()
@app.get('/health')
def health(): return {'status':'ok'}
@app.get('/employees')
def employees(s:Session=Depends(db)): return s.query(Employee).all()
@app.get('/departments')
def departments(s:Session=Depends(db)): return s.query(Department).all()
@app.get('/roles')
def roles(s:Session=Depends(db)): return s.query(Role).all()
@app.get('/skills')
def skills(s:Session=Depends(db)): return s.query(Skill).all()
@app.get('/headcount/summary')
def headcount_summary(s:Session=Depends(db)): return summary(s.query(Department).all())
@app.get('/hiring/priorities')
def priorities(s:Session=Depends(db)):
 rs=s.query(Role).all(); ranked=sorted([{'role_title':r.role_title,'department':r.department,'score':score(r)} for r in rs],key=lambda x:x['score'],reverse=True)
 return ranked[:10]
@app.get('/attrition/high-risk')
def high_risk(s:Session=Depends(db)): return s.query(AttritionRisk).filter(AttritionRisk.risk_score>=61).all()
@app.post('/advisor/query')
def advisor(q:AdvisorQuery,s:Session=Depends(db)):
 depts=s.query(Department).all();top=min(depts,key=lambda d:d.current_headcount/d.target_headcount)
 return answer(q.question,{'top_gap':top.department_name,'department_count':len(depts)})
