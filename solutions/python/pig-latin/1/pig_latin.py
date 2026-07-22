def translate(text):
    return " ".join(translate_word(word) for word in text.split())

def translate_word(word):
    vowels = "aeiou"

    if word[0] in vowels or word.startswith(("xr", "yt")):
        return word + "ay"

    for i, letra in enumerate(word):
        if word[i:i+2] == "qu":
            i += 2
            break
        if letra == "y" and i > 0:
            break
        if letra in vowels:
            break
    else:
        i = len(word)
    return word[i:] + word[:i] + "ay"