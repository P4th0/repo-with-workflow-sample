import sys

def check_pithagorian_triplet(a, b, c):
    return a**2 + b**2 == c**2

if __name__ == "__main__":
    if len(sys.argv) != 4:
        print("Usage: python sample.py <a> <b> <c>")
        sys.exit(1)

    try:
        a = int(sys.argv[1])
        b = int(sys.argv[2])
        c = int(sys.argv[3])
    except ValueError:
        print("Please provide three integers.")
        sys.exit(1)

    if check_pithagorian_triplet(a, b, c):
        print(f"{a}, {b}, and {c} form a Pythagorean triplet.")
    else:
        print(f"{a}, {b}, and {c} do not form a Pythagorean triplet.")