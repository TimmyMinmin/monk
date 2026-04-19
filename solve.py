import base64

b64 = "เอา string base64 มาวางตรงนี้"
data = base64.b64decode(b64)

for k in range(256):
    decoded = bytes([b ^ k for b in data])
    if b'Cl@sh6Bfl4g{' in decoded:
        print("KEY:", k)
        print(decoded)
