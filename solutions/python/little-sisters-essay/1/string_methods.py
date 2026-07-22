def capitalize_title(title):
    ctitle = title.title()

    return ctitle

def check_sentence_ending(sentence):
    return sentence.endswith((".", "!", "?"))

def clean_up_spacing(sentence):
    return sentence.strip()

def replace_word_choice(sentence, old_word, new_word):
    return sentence.replace(old_word, new_word)
