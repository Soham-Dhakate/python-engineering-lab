def convert_decimal(num: int):
    print(f"\nDecimal     : {num}")
    print(f"Binary      : {bin(num)[2:]}")
    print(f"Octal       : {oct(num)[2:]}")
    print(f"Hexadecimal : {hex(num)[2:].upper()}")
    if num >= 0:
        twos_comp = format((1 << 8) - (num & 0xFF), "08b")
        print(f"8-bit 2's Complement of -{num}: {twos_comp}")


if __name__ == "__main__":
    print("--- COA Number Systems Converter ---")
    raw = input("Enter a decimal integer: ").strip()
    try:
        convert_decimal(int(raw))
    except ValueError:
        print("[!] Please enter a valid integer.")
