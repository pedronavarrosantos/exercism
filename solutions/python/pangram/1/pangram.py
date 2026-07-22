alfabeto = list("abcdefghijklmnopqrstuvwxyz")

def is_pangram(sentence):
    
    for letter in alfabeto:
        
        if sentence.lower().find(letter) != -1:
            everyLetter = True
        else:
            everyLetter = False
            break

    return everyLetter
            
