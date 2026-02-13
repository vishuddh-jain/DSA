def get_char(value):
    if value <= 0 or value >26:
        return ""
    return chr(97 + value -1)
print(get_char)


def return_all_Codes(input):
    if input == "":
        return ['']
    
    if len(input) == 1:
        single_char = get_char(int(input))
        return single_char
    
    single_digit = int(input[0:1])
    double_digit = int(input[0:2])
    mainAns = []

    ansWithoutFirstDigit = return_all_Codes(input[1:])
    
    for eachAns in ansWithoutFirstDigit:
        mainAns.append(get_char(single_digit) + eachAns)

    if double_digit>=10 and double_digit<=26:
        ansWithoutDoubleDigit = return_all_Codes(input[2:])
        for eachAns in ansWithoutDoubleDigit:
            mainAns.append(get_char(double_digit) + eachAns)

    return mainAns

ans = return_all_Codes("1123") 
print(ans)
