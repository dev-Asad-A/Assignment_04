import hashlib

def generate_keys():
    p = 5
    q = 11

    n = p * q
    phi = (p - 1) * (q - 1)

    e = 3
    while True:
        if (phi % e != 0):
            break
        e += 2

    d = 1
    while (e * d) % phi != 1:
        d += 1

    return (e, n), (d, n)


def get_hash(message):
    return sum(ord(c) for c in message) % 55

def sign(private_key, message):
    d, n = private_key
    h = get_hash(message)
    return pow(h, d, n)


def verify(public_key, message, signature):
    e, n = public_key
    h = get_hash(message)
    return h == pow(signature, e, n)


if __name__ == "__main__":

    public_key, private_key = generate_keys()

    print("Public Key:", public_key)
    print("Private Key:", private_key)

    message = input("\nEnter message: ")

    signature = sign(private_key, message)
    print("\nSignature:", signature)

    if verify(public_key, message, signature):
        print("Verification: VALID ")
    else:
        print("Verification: INVALID ")

   
    
    print("\n--- Tamper Test ---")

    modified = message + "x"

    if verify(public_key, modified, signature):
        print("Modified Message: VALID ")
    else:
        print("Modified Message: INVALID ")