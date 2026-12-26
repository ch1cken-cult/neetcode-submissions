class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        dict = {}
        for i, str in enumerate(strs):
            key = "".join(sorted(str))
            if key in dict:
                dict[key].append(str)
            else:
                dict[key] = [str]
        return list(dict.values())