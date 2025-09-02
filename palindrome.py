def isPalindrome(x: int) -> bool:
    if x < 0:
            return False

    original = x

    y = 0

    while x > 0:
            r = x % 10
            x = x // 10
            y = y * 10 + r


    print(x, y, original)
            
    return y == original

    print(x == original)


print(isPalindrome(-123421))    