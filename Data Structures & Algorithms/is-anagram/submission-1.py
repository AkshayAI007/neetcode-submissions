#Thinking:
'''
Anagram :Two strings are anagram 

if the count of letter and the letters themselves are same

this prob requires to 
1. Track all unique letters
2. Track the freq of occurance of each letter
3. Compare if both are same 
'''

class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        if len(s) != len(t):
            return False

        dict_s, dict_t = {}, {}

        for char in s:
            dict_s[char] = dict_s.get(char, 0) + 1

        for char in t:
            dict_t[char] = dict_t.get(char, 0) + 1

        return dict_s == dict_t