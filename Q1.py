import string


def gcd(a, b):
    while b != 0:
        a, b = b, a % b
    return a


def mod_inverse(e, phi):
    for d in range(1, phi):
        if (e * d) % phi == 1:
            return d
    return None




def generate_keys(p, q):
    n = p * q
    phi = (p - 1) * (q - 1)

    e = 3
    while gcd(e, phi) != 1:
        e += 2

    d = mod_inverse(e, phi)

    return (e, n), (d, n)



def encrypt(public_key, message):
    e, n = public_key
    cipher = []

    for char in message.upper():
        num = ord(char) - 65  
        cipher.append(pow(num, e, n))

    return cipher


def decrypt(private_key, cipher):
    d, n = private_key
    message = ""

    for num in cipher:
        message += chr((pow(num, d, n)) + 65)

    return message



p = 5
q = 11

public_key, private_key = generate_keys(p, q)

print("Public Key:", public_key)
print("Private Key:", private_key)

msg = input("\nEnter message: ")

encrypted = encrypt(public_key, msg)
print("\nEncrypted:", encrypted)

decrypted = decrypt(private_key, encrypted)
print("Decrypted:", decrypted)