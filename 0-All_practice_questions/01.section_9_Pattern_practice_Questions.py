'''
n = int(input("no. of sides of square be: "))
lst = []
def generate_square(n):
    for i in range (n):
        lst.append('*' * n)
    return lst


if __name__ == "__main__":
    print(generate_square(n))

'''

"""
n = int(input("Enter a no.: "))
def generate_hollow_square(n):
    return['*' * n, *['*' + ' ' * (n-2) + '*' for _ in range(n-2)], '*' * n, ]

print(generate_hollow_square(n))
"""

'''
def generate_hollow_square(n):
    if n ==1:
        return ['*']        
    row = '*' * n
    middle = ['*' + ' ' * (n-2) + '*' for i in range(n-2)]
    return [row] + middle + [row]

print(generate_hollow_square(1))
'''

"""
pattern = []
def generate_rectangle(n,m):
    if 100>=n>=1 and 100>=m>=1:
        for i in range(n):
            pattern.append('*' * m) 
        return pattern

print(generate_rectangle(4,5))
"""

"""
def generate_triangle(n):
    pattern = []
    for i in range(n):
        pattern.append('*' * (i+1))
    return pattern

print(generate_triangle(4))
"""

'''
def generate_triangle(n):
    pattern = []
    for i in range(n):
        pattern.append('*' * (n - i))
    return pattern

print(generate_triangle(4))
'''    

'''
def generate_pyramid(n):
    pattern = []
    for i in range(n):
        pattern.append(' ' * ((n-1)-i) +'*' * ((2*(i+1))-1) + ' ' * ((n-1)-i))
    return pattern
print(generate_pyramid(3))
'''

'''
def generate_inverted_pyramid(n):
    pattern = []
    for i in range(n):
        pattern.append(' ' * i + '*'* (2*(n - i)-1) + ' ' * i)
    return pattern

print(generate_inverted_pyramid(3))
'''

'''
def generate_number_triangle(n):
    pattern = []
    m = 0 
    for i in range(n):
        m = m + 1
        pattern.append(str(m) * (i+1))
    return pattern

print(generate_number_triangle(3))
'''

'''
def generate_floyd_triangle(n):
    num = 1
    pattern = []
    for i in range(n):
        row = []
        for j in range(i+1):
            row.append(str(num))
            num +=1
        pattern.append(" ".join(row))
    return pattern

print(generate_floyd_triangle(3))
'''

'''
def generate_diamond(n):    
    pattern = []
    for i in range(n):
        pattern.append(' ' * ((n-1)-i) + '*' * ((2*(i+1))-1) + ' ' * ((n-1)-i))
    for i in range(n-1):
        pattern.append(' ' * (i+1) + '*'* (2*(n - (i+1))-1) + ' ' * (i+1))
    return pattern

print(generate_diamond(3))
'''

'''
def generate_right_angled_triangle(n):
    pattern = []
    if 1 <= n <= 100:
        for i in range(n):
            pattern = (' ' * (n- (i+1)) + '*' * (i+1))
        return pattern

print(generate_right_angled_triangle(3))

'''

'''
def generate_sandglass(n):
    pattern = []
    for i in range(n):
        pattern.append(' ' * i + '*' * (2*(n-i) - 1) + ' ' * i)
    for i in range(n-1):
        pattern.append(' ' * ((n-1)-(1+i)) + '*' * (2*(i+2) -1) + ' ' * ((n-1)-(1+i)))
    return pattern

print(generate_sandglass(3))
'''

'''
def generate_hollow_right_angled_triangle(n):
    pattern = []
    for i in range(n):
        if i == 1:
            pattern.append('*')
        elif 2 <= i < n:
            pattern.append('*' + ' ' * (i-2) + '*' )
    pattern.append('*' * n)
    return pattern
    
print(generate_hollow_right_angled_triangle(5))    
'''

'''
def generate_hollow_inverted_right_angled_triangle(n):
    pattern = []
    for i in range(n):
        if i == 1:
            pattern.append('*' * n)
        elif 2 <= i <= n-1:
            pattern.append('*' + ' ' * (n-(i+1)) + '*')
    pattern.append('*')
    return pattern

print(generate_hollow_inverted_right_angled_triangle(7))
'''  

'''
def generate_number_pyramid(n):
    pattern = []
    for i in range(1, n+1):
        spaces = ' ' * (n-i)
        numbers= ' '.join(str(j) for j in range(1, i+1)) 
        # .join() combines them into a single string with spaces in between.
        # For i=3 → '1 2 3' (a string, not a list)
        # For i=5 → '1 2 3 4 5' (still a string)
        pattern.append(spaces + numbers + spaces)
    return pattern
print(generate_number_pyramid(4))
'''

'''
# work and why .join is used 

# Without .join() (manual concatenation)
result = ""
for j in range(1, 4):
    result += str(j) + " "  # Adds extra space at the end
result = result.strip()  # Removes trailing space
print(result)  # Output: "1 2 3" (string)

# With .join() (cleaner and efficient)
result = ' '.join(str(j) for j in range(1, 4))
print(result)  # Output: "1 2 3" (string)
print(type(result))  # <class 'str'> (not a list!)
'''



### Different Concept Question From Functions ..................

def calculate_lift_rounds(n, capacity):
    # Calculate the number of rounds needed
    rounds = (n + capacity - 1) // capacity  # This ensures rounding up
    return rounds

# Example usage
n = int(input("Enter the total number of people: "))
capacity = int(input("Enter the lift capacity: "))
print("Number of rounds the lift has to make:", calculate_lift_rounds(n, capacity))

#### USE OF FLOOR DIVISIONS
# Positive numbers
print(10 // 3)  # Output: 3 (10 / 3 = 3.333, floor is 3)

# Negative numbers
print(-10 // 3)  # Output: -4 (-10 / 3 = -3.333, floor is -4)

# Mixed types
print(10.5 // 3)  # Output: 3.0 (result is a float if one operand is a float)
