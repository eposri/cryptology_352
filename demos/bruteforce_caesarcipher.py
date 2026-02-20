'''
TryHackMe room: Cryptography Basics - Historical Ciphers
<https://tryhackme.com/room/cryptographybasics>

Knowing that XRPCTCRGNEI was encrypted using 
Caesar Cipher, what is the original plaintext?

This brute force program outputs all possible Caesar
Cipher plaintext combinations given a ciphertext input.
'''

# s = 'XRPCTCRGNEI'
# answer = Left shift of 15: ICANENCRYPT
s = input('Enter Caesar Ciphertext to decrypt: ').strip()

lis = list(s)

# nested loop to iterate
#   1.) all possible shift keys (25)
#   2.) given Caesar ciphertext
for shift in range(1, 26):
    R_shift = []
    L_shift = []

    for i in lis:
        # get ordinal/ASCII value of char in terms of 0-25
        x = ord(i) - ord('A')

        r = (x + shift) % 26
        r += ord('A')
        R_shift.append(chr(r))

        l = (x - shift) % 26
        l += ord('A')
        L_shift.append(chr(l))
    
    print(f'Right shift of {shift}: ', ''.join(R_shift))
    print(f'Left shift of {shift}: ', ''.join(L_shift), "\n")

