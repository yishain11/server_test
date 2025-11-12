def fence_encrypt(text: str):
    print(f"got text: {text} to encrypt")
    splitted_text = [c for c in text]
    odd_char = ""
    even_char = ""
    for i, char in enumerate(splitted_text):
        if char.isspace():
            continue
        if i % 2 == 0:
            even_char += char
        else:
            odd_char += char
    final_text = even_char + odd_char
    print(f"encrypted: {final_text}")
    return final_text


def fence_decrypt(text: str):
    text = text.replace(" ", "")
    print(f"got text: {text} to decrypt")
    mid = len(text) // 2
    even = [c for i, c in enumerate(text) if i <= mid]
    odd = [c for i, c in enumerate(text) if i > mid]
    print("even", even)
    print("odd", odd)
    final_text = ""
    while len(even) > 0 or len(odd) > 0:
        if len(even) > 0:
            char = even.pop(0)
            final_text += char
        if len(odd) > 0:
            char = odd.pop(0)
            final_text += char
    print("final_text", final_text)
    return final_text
