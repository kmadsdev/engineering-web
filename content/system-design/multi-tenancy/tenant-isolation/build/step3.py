# The tenant comes out of a signed token, and from nowhere else. Run: python3 step3.py
import base64, hashlib, hmac, json
SECRET, NOW = b"only-the-login-service-knows-this", 1798020000   # a fixed clock, so that every run prints the same

def b64(data): return base64.urlsafe_b64encode(data).rstrip(b"=").decode()
def unb64(text): return base64.urlsafe_b64decode(text + "=" * (-len(text) % 4))
def sign(text): return b64(hmac.new(SECRET, text.encode(), hashlib.sha256).digest())

def issue(user, tenant):                                     # the login service, after the password was right
    head = b64(json.dumps({"alg": "HS256", "typ": "JWT"}, separators=(",", ":")).encode())
    body = b64(json.dumps({"sub": user, "tenant": tenant, "exp": NOW + 900}, separators=(",", ":")).encode())
    return f"{head}.{body}.{sign(head + '.' + body)}"

def tenant_of(request):                                      # the only function in Folha that says who asks
    head, body, signature = request["Authorization"].split(" ")[1].split(".")
    if not hmac.compare_digest(signature, sign(head + "." + body)): raise PermissionError("401 signature is wrong")
    claims = json.loads(unb64(body))
    if claims["exp"] < NOW: raise PermissionError("401 token is too old")
    return claims["tenant"]                                  # request["X-Tenant"] is never read

if __name__ == "__main__":
    token = issue("rita", 4711)
    head, body, signature = token.split(".")
    for name, part in ("header", head), ("payload", body), ("signature", signature): print(f"{name:10}{part}")
    print("reads as ", unb64(body).decode())
    print("tenant   ", tenant_of({"Authorization": "Bearer " + token, "X-Tenant": "12"}), "(the request also said X-Tenant: 12)")
    forged = b64(unb64(body).replace(b"4711", b"12"))
    try: tenant_of({"Authorization": f"Bearer {head}.{forged}.{signature}"})
    except PermissionError as error: print("forged   ", error)
