def largestDigit(n):
    largest = 0

    while n > 0:
        lastdigit = n % 10

        if lastdigit > largest:
            largest = lastdigit

        n = n // 10

    return largest

n = 1582
print(largestDigit(n))