class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        dic = {}

        for x in strs:
            finallist = [0] * 26  # Fresh count array for each word
            
            for y in x:
                finallist[ord(y) - 97] += 1
            
            key = tuple(finallist)
            
            if key not in dic:
                dic[key] = []  # Initialize empty list if new key
            
            dic[key].append(x)  # Append string directly to the key's list

        return list(dic.values())