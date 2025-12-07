def palindrome(x):
    left=0
    right=len(x)-1
    while right>=left:
        if not x[left]==x[right]:
            return False
        left+=1
        right-=1
    return True
print("Is this a palindrome")
print(palindrome("s; Pneumonoultramicroscopicsilicovolcanoconiosis"))