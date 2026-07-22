def equilateral(sides):
    a, b, c = sides
    if a > 0 and b > 0 and c > 0:
        if a == c and a == b and b == c:
            return True
        else:
            return False
    else: 
        return False

def isosceles(sides):
    a, b, c = sides
    if a > 0 and b > 0 and c > 0 and a + b >= c and b + c >= a and a + c >= b:
        if (a == b and c != a) or (b == c and a != b) or (c == a and b != a) or (c == a and b == a):
            return True
        else:
            return False
    else: 
        return False


def scalene(sides):
    a, b, c = sides
    if a > 0 and b > 0 and c > 0 and a + b >= c and b + c >= a and a + c >= b:
        if a != b and b != c and c!= a:
            return True
        else:
            return False
    else:
        return False
