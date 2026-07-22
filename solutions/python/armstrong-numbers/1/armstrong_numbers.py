def is_armstrong_number(number):
    dissected_number = len(str(number))
    return number == armstrong_sum(number, dissected_number)

def armstrong_sum(n, dissected_number):
    if n == 0:
        return 0
    d = n % 10
    return d ** dissected_number + armstrong_sum(n // 10, dissected_number)

