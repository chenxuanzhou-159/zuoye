import hashlib
def md5jm(c):
    x=hashlib.md5(c.encode()).hexdigest()
    return x
