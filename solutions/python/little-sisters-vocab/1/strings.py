def add_prefix_un(word):
    return "un" + word

def make_word_groups(vocab_words):
    prefix = vocab_words[0]
    separator = ' :: ' + prefix
    return separator.join(vocab_words)

def remove_suffix_ness(word):
    op = word.removesuffix("ness")

    if op[-1] == "i":
        op = op[:-1] + "y"
    return op

def adjective_to_verb(sentence, index):
    """Change the adjective within the sentence to a verb.

    Parameters:
        sentence (str): The word used in a sentence as an adjective.
        index (int): Index of the adjective to remove and transform.

    Returns:
        str: The extracted adjective in verb form.

    Examples:
        >>> adjective_to_verb('It got dark as the sun set.', 2)
        'darken'

        >>> adjective_to_verb('The ink stains her fingers black.', -1)
        'blacken'

    """

    words = sentence.split()
    adjective = words[index].rstrip(".")
    return adjective + "en"
