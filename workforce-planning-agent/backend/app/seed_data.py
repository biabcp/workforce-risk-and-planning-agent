from .models import *
from .database import SessionLocal
from datetime import datetime
import random

def seed():
 s=SessionLocal()
 if s.query(Employee).count(): return
 depts=["Engineering","Product","Cybersecurity","Data & Analytics","Finance","HR / People Operations","Sales","Customer Operations"]
 for i,d in enumerate(depts,1):
  s.add(Department(id=i,department_name=d,leader=f"Leader {i}",current_headcount=8+i,approved_headcount=10+i,target_headcount=12+i,budget=2_000_000+i*100_000,current_compensation_spend=1_700_000+i*90_000,open_requisitions=2 if i<7 else 1))
 roles=["Software Engineer","Senior Software Engineer","Data Engineer","Data Analyst","AI Governance Analyst","Security Engineer","GRC Analyst","Product Manager","Technical Program Manager","Finance Manager","HR Business Partner","Recruiter","Customer Operations Manager","Sales Operations Analyst","Cloud Infrastructure Engineer"]
 for i in range(75):
  s.add(Employee(first_name=f"Emp{i}",last_name="Demo",department=depts[i%8],job_title=roles[i%len(roles)],compensation=80000+(i%10)*15000,engagement_score=40+(i%60),performance_rating=2.5+(i%3),manager=f"Manager {i%12}",status='active'))
 for i,r in enumerate(roles*3)[:35]: s.add(Role(role_title=r,department=depts[i%8],current_count=1+(i%4),target_count=3+(i%4),open_requisitions=i%2,criticality='high' if i%4==0 else 'medium',average_compensation=110000+(i%5)*10000))
 skills=["Python","SQL","Data Governance","Machine Learning","AI Risk Management","Cybersecurity","Cloud Infrastructure","Azure","AWS","SOC 2","ISO 27001","NIST CSF","Project Management","Agile Delivery","Financial Planning","Recruiting Operations","Workforce Planning","People Management","Customer Success","Business Analysis","Prompt Engineering","Responsible AI","Model Evaluation","Data Engineering","Change Management"]
 for i,k in enumerate(skills,1): s.add(Skill(id=i,skill_name=k,category='AI / Machine Learning' if 'AI' in k else 'General',strategic_importance=1+(i%5),current_employee_count=3+(i%7),target_employee_count=10))
 for i in range(18):
  score=85 if i<10 else 50
  lvl='Critical' if score>80 else 'Medium'
  s.add(AttritionRisk(employee_id=i+1,risk_score=score,risk_level=lvl,risk_factors='Low engagement;critical role',recommended_action='Retention plan + manager check-in'))
 for n,t in [("Baseline","baseline"),("Growth","growth"),("Hiring Freeze","freeze"),("Budget Reduction","budget"),("AI Transformation","ai")]: s.add(WorkforceScenario(scenario_name=n,scenario_type=t,assumptions='{}',projected_headcount=80,projected_budget=16_000_000))
 s.add(AuditLog(action='seed_loaded',details='Initial data',created_at=datetime.utcnow()));s.commit()
