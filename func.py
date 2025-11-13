def caesar_cipher(text: str, offset: int):
    cipher_text = ""
    for char in text:
        if char == " ":
            cipher_text += " " 
        elif 97 <= ord(char.lower()) <= 122:
            if (ord(char) + offset) > 122:
                cng_char = (ord(char) + offset)
                while cng_char > 122:
                    cng_char -= 26
                cipher_text += chr(cng_char)
            else:
                cipher_text += chr(ord(char) + offset)
    return cipher_text

def caesar_uncipher(text: str, offset: int):
    uncipher_text = ""
    for char in text:
        if char == " ":
            uncipher_text += " " 
        elif (ord(char) - offset) < 97:
            cng_char = (ord(char) - offset)
            while cng_char < 97:
                cng_char += 26
            uncipher_text += chr(cng_char)
        else:
            uncipher_text += chr(ord(char) - offset)
    return uncipher_text


def fence_cipher(text: str):
    l1 = []
    l2 = []
    cng_text = list(text)
    for i, v in enumerate(cng_text):
        if i % 2 == 0:
            l1.append(v)
        else:
            l2.append(v)
    return("".join(l1) + "".join(l2))


def fence_uncipher(text: str):
    uncipher_text = ""
    n = len(text) // 2
    even = False

    if len(text) % 2 == 0:
        l1 = text[:n]
        l2 =  text[n:]
        even = True
    else:
        l1 = text[:n + 1]
        l2 =  text[n + 1:]

    for i in range(n):
        uncipher_text += l1[i]
        uncipher_text += l2[i]

    if not even:
         uncipher_text += l1[-1]

    return uncipher_text

