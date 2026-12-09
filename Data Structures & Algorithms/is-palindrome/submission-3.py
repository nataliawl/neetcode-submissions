class Solution:
    def isPalindrome(self, s: str) -> bool:
        pom = ''.join(char.lower() for char in s if char.isalnum())
        i, j = 0, len(pom) - 1
        while i < j:
            if pom[i] != pom[j]:
                return False
            i += 1
            j -= 1
        return True