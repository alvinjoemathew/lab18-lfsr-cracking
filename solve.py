import os
os.chdir(os.path.join(os.path.expanduser("~"), "Downloads"))

with open("flag.enc", "rb") as f:
    data = f.read()

def tick(bits, tap1, tap2, mirror):
    feedback = bits[tap1] ^ bits[tap2]
    if not mirror:
        output_bit = bits[-1]
        new_bits = [feedback] + bits[:-1]
    else:
        output_bit = bits[0]
        new_bits = bits[1:] + [feedback]
    return new_bits, output_bit

def gen_byte(bits, tap1, tap2, reverse, mirror):
    out_bits = []
    for _ in range(8):
        bits, bit = tick(bits, tap1, tap2, mirror)
        out_bits.append(bit)
    if reverse:
        out_bits = out_bits[::-1]
    byte_val = int("".join(map(str, out_bits)), 2)
    return bits, byte_val

def to_bits(n, length):
    return [(n >> (length-1-i)) & 1 for i in range(length)]

candidates = [(3263,153642),(3262,153643),(3261,153644),(3260,153645),(3259,153646),(3258,153647),(3257,153648),(3256,153649),(3255,153650),(3254,153651),(3253,153652),(3252,153653),(3251,153654),(3250,153655),(3249,153656),(3248,153657),(3247,153658),(3246,153659),(3245,153660),(3244,153661),(3243,153662),(3242,153663),(3241,153664),(3240,153665),(3239,153666),(3238,153667),(3237,153668),(3236,153669),(3235,153670),(3234,153671),(3233,153672),(3232,153673)]

r1_taps = (1,6)
r2_taps = (4,10)
mirror = False
reverse = True
modval = 255

for r1seed, r2seed in candidates:
    b1 = to_bits(r1seed, 12)
    b2 = to_bits(r2seed, 19)
    out = bytearray()
    for _ in range(len(data)):
        b1, byte1 = gen_byte(b1, r1_taps[0], r1_taps[1], reverse, mirror)
        b2, byte2 = gen_byte(b2, r2_taps[0], r2_taps[1], reverse, mirror)
        out.append((byte1 + byte2) % modval)
    decrypted = bytes(x ^ y for x, y in zip(data, out))
    if decrypted[12:16] == b"IHDR":
        print(f"VALID PNG FOUND with r1={r1seed} r2={r2seed}")
        with open("flag.png", "wb") as f:
            f.write(decrypted)
        print("Saved as flag.png")

print("DONE")