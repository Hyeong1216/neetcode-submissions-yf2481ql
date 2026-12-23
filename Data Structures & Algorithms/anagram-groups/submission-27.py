class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        result = {}
        for string in strs:
            temp = [0] * 26
            for c in string:
                temp[ord(c)-ord('a')] += 1
            key = tuple(temp)
            if key not in result:
                result[key] = [string]
            else:
                result[key].append(string)
        return list(result.values())
            
            