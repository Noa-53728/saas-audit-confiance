from .database import SessionLocal
from . import models
from datetime import datetime

def create_scan(domain: str, result):
    db = SessionLocal()
    s = models.Scan(domain=domain, result=result, created_at=datetime.utcnow())
    db.add(s)
    db.commit()
    db.refresh(s)
    db.close()
    return s

def get_scan(scan_id: int):
    db = SessionLocal()
    s = db.query(models.Scan).filter(models.Scan.id == scan_id).first()
    db.close()
    return s

def get_user_by_email(email: str):
    db = SessionLocal()
    u = db.query(models.User).filter(models.User.email == email).first()
    db.close()
    return u

def create_user(email: str):
    db = SessionLocal()
    u = models.User(email=email)
    db.add(u)
    db.commit()
    db.refresh(u)
    db.close()
    return u
