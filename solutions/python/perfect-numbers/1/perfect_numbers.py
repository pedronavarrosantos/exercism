def classify(number):
    if number < 1:
        raise ValueError("Classification is only possible for positive integers.")

    aliquot_sum = 0

    for divisor in range(1, number):
        if number % divisor == 0:
            aliquot_sum += divisor

    if aliquot_sum == number:
        return "perfect"
    elif aliquot_sum > number:
        return "abundant"
    else:
        return "deficient"
