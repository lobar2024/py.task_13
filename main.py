def to_binary(n):
    if n == 0: return "0"
    bits = []
    while n:
        bits.append(str(n % 2))
        n //= 2
    return ''.join(reversed(bits))

def to_base(n, base):
    digits = "0123456789ABCDEF"
    if n == 0: return "0"
    result = []
    while n:
        result.append(digits[n % base])
        n //= base
    return ''.join(reversed(result))

def from_base(s, base):
    return int(s, base)

def add_binary(a, b):
    return bin(int(a,2) + int(b,2))[2:]

if __name__ == "__main__":
    for n in [0, 10, 42, 255]:
        print(f"  {n:>3} → bin:{to_binary(n):>8}  hex:{to_base(n,16):>4}  oct:{to_base(n,8):>4}")

    print("\nIkkilik qo'shish:")
    print(f"  1010 + 1011 = {add_binary('1010','1011')}")  # 10101
