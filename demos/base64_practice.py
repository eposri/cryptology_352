import base64
# https://docs.python.org/3/library/base64.html#module-base64

# str = "cryptographyisuseful"
str = input('Enter a string to encode with Base64: ').strip()

# encoded_str = base64.b64encode(str.encode()).decode()
# prints b'Y3J5cHRvZ3JhcGh5aXN1c2VmdWw='

encoded_str = base64.b64encode(str.encode()).decode()
# .decode() converts to type str for output to console
# Y3J5cHRvZ3JhcGh5aXN1c2VmdWw=

print(encoded_str)

s = "dGhlIHNlY3JldCB3b3JkIGlzIDogd2F0ZXJtZWxvbg=="
decoded_s = base64.b64decode(s).decode()

print(decoded_s)