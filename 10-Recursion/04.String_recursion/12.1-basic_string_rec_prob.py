def remove_character(s,ch):
    if (len(s) == 0 or s == ''):
        return s
    
    smallans = remove_character(s[1:], ch)

    if s[0] == ch:
        return smallans
    else:
        return s[0] + smallans
s = 'abcdzzz'
ans = remove_character(s,'z')
print(ans)