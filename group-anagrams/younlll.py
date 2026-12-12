class Solution:
    # Time: O(n*klogk) | Space: O(n*k)
    def groupAnagrams(self, strs: list[str]) -> list[list[str]]:
        anagrams = {}
        
        for st in strs:
            key = tuple(sorted(st))
            
            if key not in anagrams:
                anagrams[key] = []
        
            anagrams[key].append(st)
        
        return list(anagrams.values())

