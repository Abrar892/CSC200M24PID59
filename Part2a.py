def reverse(phrase):
    stack=[]
    word=""
    for ch in phrase:
        if ch !=' ':
            word+=ch
        else:
            if word!="":
                stack.append(word)
                word=""
    if word:
        stack.append(word)
    
    reversed_phrase=""
    while len(stack)>0:
        reversed_phrase+=stack.pop()
        if len(stack)>0:
            reversed_phrase+=" "
    return reversed_phrase



phrase = "I am from University of Engineering and Technology Lahore"
result = reverse(phrase)
print(result)