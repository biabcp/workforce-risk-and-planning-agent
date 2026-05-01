from app.engine.headcount_engine import staffing_band
from app.engine.attrition_risk_engine import level

def test_staffing_band():
    assert staffing_band(0.92)=="Healthy"
    assert staffing_band(0.8)=="Watch"

def test_attrition_levels():
    assert level(20)=="Low"
    assert level(90)=="Critical"
