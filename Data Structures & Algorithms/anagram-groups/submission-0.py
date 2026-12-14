class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        data = dict()
        for s in strs:
            inner = dict()
            for char in s:
                if char in inner:
                    inner[char] += 1
                else:
                    inner[char] = 1
            if tuple(sorted(inner.items())) in data:
                data[tuple(sorted(inner.items()))].append(s)
            else:
                data[tuple(sorted(inner.items()))] = [s]
        
        return list(data.values() )                