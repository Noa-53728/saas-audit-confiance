import os
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from . import scanner, auth, crud, database
from .database import Base, engine
from .models import Scan, User
from .schemas import DomainRequest
from fastapi import Depends, HTTPException
from .deps import get_current_user

app = FastAPI(title='Audit Confiance Numerique - MVP')

app.add_middleware(
    CORSMiddleware,
    allow_origins=['*'],
    allow_credentials=True,
    allow_methods=['*'],
    allow_headers=['*'],
)

Base.metadata.create_all(bind=engine)

@app.get('/api/health')
def health():
    return {'status': 'ok'}

@app.post('/api/scan')
async def scan_domain(req: DomainRequest, user=Depends(get_current_user)):
    # launches scan and saves result
    result = await scanner.run_scan(req.domain)
    scan = crud.create_scan(domain=req.domain, result=result)
    return {'id': scan.id, 'domain': req.domain, 'score': result.get('score'), 'scans': result.get('scans')}

@app.get('/api/scan/{scan_id}')
def get_scan(scan_id: int, user=Depends(get_current_user)):
    s = crud.get_scan(scan_id)
    if not s:
        raise HTTPException(status_code=404, detail='Scan not found')
    return {'id': s.id, 'domain': s.domain, 'result': s.result, 'created_at': s.created_at.isoformat()}
