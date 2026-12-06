def isPalindrome(n):
    num = n
    revNum = 0

    while num > 0:
        lastdigit = num % 10
        revNum = (revNum * 10) + lastdigit
        num = num // 10
        
    if revNum == n:
        return True
    else:
        return False

n = 121
print(isPalindrome(n))