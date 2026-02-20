import hashlib
# https://docs.python.org/3/library/hashlib.html#hashlib.md5

str = "hashes are cool"

h = hashlib.md5(x.encode()).hexdigest()

print(h)