from fastapi import APIRouter, HTTPException, Request
from .schemas import MagicRequest
from .config import SECRET_KEY, JWT_EXP_DAYS, EMAIL_FROM, DEV_MAGIC_BYPASS
import jwt, time
from . import email_sender, crud

router = APIRouter()

def create_magic_token(email: str, ttl_seconds: int = 900):
    payload = {'sub': email, 'exp': int(time.time()) + ttl_seconds}
    return jwt.encode(payload, SECRET_KEY, algorithm='HS256')

def create_jwt(email: str):
    payload = {'sub': email, 'exp': int(time.time()) + JWT_EXP_DAYS * 24 * 3600}
    return jwt.encode(payload, SECRET_KEY, algorithm='HS256')

@router.post('/api/auth/magic-link')
def magic_link(req: MagicRequest):
    email = req.email
    token = create_magic_token(email)
    # send email with link (frontend callback /magic?token=...)
    link = f"http://localhost:3000/magic-callback?token={token}"
    if DEV_MAGIC_BYPASS:
        # in dev, return token directly
        return {'magic_token': token, 'link': link}
    try:
        email_sender.send_magic_link(email, link)
        return {'status': 'sent'}
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@router.get('/api/auth/verify')
def verify(token: str):
    # verify magic token, issue JWT
    try:
        payload = jwt.decode(token, SECRET_KEY, algorithms=['HS256'])
        email = payload.get('sub')
        if not email:
            raise Exception('no email in token')
        # create or fetch user
        user = crud.get_user_by_email(email) or crud.create_user(email)
        jwt_token = create_jwt(email)
        return {'access_token': jwt_token}
    except jwt.ExpiredSignatureError:
        raise HTTPException(status_code=400, detail='Magic token expired')
    except Exception as e:
        raise HTTPException(status_code=400, detail=str(e))
