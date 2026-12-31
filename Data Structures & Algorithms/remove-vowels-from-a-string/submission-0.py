class Solution:
    def removeVowels(self, s: str) -> str:
        vowels = ['a', 'e', 'i', 'o', 'u']
        modified_string = ""
        for char in s:
            if char not in vowels:
                modified_string += char
        

        return modified_string


