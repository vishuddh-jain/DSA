"""
def power2(n):
    if n == 1:
        return 2
    small_ans = power2(n-1)
    ans = 2*small_ans
    return ans

print(power2(8))
"""

"""
def SumOfNumbersTillN(n):
    if n == 1:
        return 1
    smallAns = SumOfNumbersTillN(n-1)
    ans = n + smallAns
    return ans

print(SumOfNumbersTillN(5))'
"""

'''
def number_of_digits(n):
    if n >= 1 and n <= 9:
        return 1
    elif n == 0:
        return 1
    
    small_number = int(n/10)
    small_ans = number_of_digits(small_number)
    ans = 1 + small_ans
    return ans

print(number_of_digits(5236))
print(number_of_digits(52))
print(number_of_digits(0))
print(number_of_digits(523))
'''

'''
def fibonacci(n):
    if n == 0:
        return 0
    if n == 1:
        return 1
    
    last = fibonacci(n-1)
    second_last = fibonacci(n-2)
    
    ans = last + second_last
    return ans

print(fibonacci(4))
'''

'''
# Here we are priniting no.s from 1 to n
def print1toN(n):
    if n <= 0:
        return 
    
    print1toN(n-1)
    
    print(n)

print1toN(5)
'''

'''
def printNto1(n):
    if n <= 0:
        return

    print(n),printNto1(n-1)

printNto1(5)
'''
'''
sum = 0
num = '123'
for i in num:
    sum+=int(i)

print(sum)
'''


# Here we have found the sum of digits of a number using recursion

# def digit_sum(n):
#     if n<10:
#         return n
#     else:
#         return n%10 + digit_sum(n//10)
    
# print(digit_sum(1234))


# #  Here we are making a power function using recursion

# def power(b,e):
#     if e == 0:
#         return 1
#     else:
#         small_ans = pow(b, e-1)
#         ans = b* small_ans
#         return ans
    
# print(power(3,2))




        