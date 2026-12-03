class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        if len(s) != len(t):
            return False

        hash_arr = [0] * 26
        for el in s:
            hash_arr[ord(el) - ord("a")] += 1

        for el in t:
            hash_arr[ord(el) - ord("a")] -= 1
        
        for num in hash_arr:
            if num != 0:
                return False
        
        return True