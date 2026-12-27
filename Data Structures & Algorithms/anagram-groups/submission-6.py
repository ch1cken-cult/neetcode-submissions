from collections import defaultdict
class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        hashmap = defaultdict(list)
        for str in strs:
            count = [0]*26
            for char in str:
                index = ord(char) - ord("a")
                count[index] += 1
            key = tuple(count)
            hashmap[key].append(str)
        return list(hashmap.values())