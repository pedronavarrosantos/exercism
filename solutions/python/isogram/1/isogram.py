def is_isogram(phrase):
    low = phrase.lower()
    
    if low == "":
        return True
    for letter in low:
        if letter == " " or letter == "-":
            continue
        if low.count(letter) > 1:
            return False
    return True
        
