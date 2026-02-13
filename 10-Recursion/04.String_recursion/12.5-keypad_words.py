keys = {
    '1':'',
    '2':'abc',
    '3':'def',
    '4':'ghi',
    '5':'jkl',
    '6':'mno',
    '7':'pqrs',
    '8':'tuv',
    '9':'wxyz'
}

def return_all_words(input):
    if input == '':
        return ['']

    ans = []
    smallinput = input[1:]
    smallInputWords = return_all_words(smallinput)

    KeyLetter = keys[input[0]]

    for MyChar in KeyLetter:
        for word in smallInputWords:
            ans.append(MyChar + word)

    return ans

ans = return_all_words('23')
print(ans)


