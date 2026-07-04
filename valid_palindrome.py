def isPalindrome(s: str) -> bool:
    result = ""
    for ch in s:
        if ch.isalnum(): #removes special characters and spaces
            result += ch.lower()

    return result == result[::-1]


#print(isPalindrome("A man, a plan, a canal: Panama"))