class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        result = []
        c_to_index = dict()
        for i in range(len(strs)):
            key = "".join(sorted(strs[i]))
            if key not in c_to_index:
                c_to_index[key] = len(result)
                result.append([strs[i]])
            else:
                result[c_to_index[key]].append(strs[i])
        return result
        