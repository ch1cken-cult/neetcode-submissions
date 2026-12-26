class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        hashmap = {}
        for str in strs:
            count = [0]*26
            for char in str:
                index = ord(char) - ord("a")
                count[index] += 1
            key = tuple(count)
            if key in hashmap:
                hashmap[key].append(str)
            else:
                hashmap[key] = [str]
        return list(hashmap.values())