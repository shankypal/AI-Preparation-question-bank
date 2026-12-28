import secrets
import time
import jwt

key = secrets.token_bytes(32)
def authorize(token, trusted_key):
    try:
        claims = jwt.decode(token, trusted_key, algorithms=["HS256"],
            issuer="demo-issuer", audience="orders",
            options={"require":["exp","iat","iss","aud","sub"]})
    except jwt.InvalidTokenError as exc:
        raise PermissionError("invalid credentials") from exc
    scope = claims.get("scope")
    if not isinstance(scope,str) or "orders:read" not in scope.split():
        raise PermissionError("insufficient permission")
    return claims["sub"]

now = int(time.time())
payload = {"sub":"alice","iss":"demo-issuer","aud":"orders","iat":now,
           "exp":now+60,"scope":"orders:read"}
token = jwt.encode(payload,key,algorithm="HS256")
print(authorize(token,key))
