def get_rounds(number):
    return [number, number + 1, number + 2]


def concatenate_rounds(rounds_1, rounds_2):
    return rounds_1 + rounds_2


def list_contains_round(rounds, number):
    return number in rounds


def card_average(hand):
    return sum(hand) / len(hand)


def approx_average_is_average(hand):
    actual_average = card_average(hand)
    first_last_average = (hand[0] + hand[-1]) / 2
    median = hand[len(hand) // 2]
    return actual_average == first_last_average or actual_average == median


def average_even_is_average_odd(hand):
    evens = hand[::2]
    odds = hand[1::2]
    return card_average(evens) == card_average(odds)


def maybe_double_last(hand):
    hand = hand.copy()
    if hand[-1] == 11:
        hand[-1] *= 2
    return hand