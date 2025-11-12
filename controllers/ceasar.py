from utils.abc_data import abc_list


def ceaser_cipher(text, offset):
    print("start to work on ceaser cipher")
    if offset > 0:
        print("working on encrypting the text")
    else:
        print("working on encrypting the text")
    print(f"the text is: {text}")
    final_text = ""
    for c in text:
        if c.isspace():
            final_text += " "
        else:
            index = abc_list.index(c)
            new_index = (index + offset) % 26
            new_char = abc_list[new_index]
            final_text += new_char
    return final_text
