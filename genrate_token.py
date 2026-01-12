import jwt, time

payload = {
    "jti": "swagger-test-1",
    "iat": int(time.time()),
    "exp": int(time.time()) + 60,
    "score": 80
}

token = jwt.encode(payload, "CHANGE_ME", algorithm="HS256")
print(token)
