from fastapi import Header, HTTPException, Depends
from .config import SECRET_KEY, DEV_MAGIC_BYPASS
import jwt
from .crud import get_user_by_email, create_user

def get_current_user(authorization: str = Header(None)):
    if DEV_MAGIC_BYPASS:
        # development bypass: return a demo user
        user = get_user_by_email('dev@local') or create_user('dev@local')
        return {'email': user.email, 'id': user.id}
    if not authorization:
        raise HTTPException(status_code=401, detail='Missing authorization header')
    try:
        scheme, token = authorization.split()
        if scheme.lower() != 'bearer':
            raise
        payload = jwt.decode(token, SECRET_KEY, algorithms=['HS256'])
        email = payload.get('sub')
        user = get_user_by_email(email)
        if not user:
            user = create_user(email)
        return {'email': user.email, 'id': user.id}
    except Exception as e:
        raise HTTPException(status_code=401, detail='Invalid token')
