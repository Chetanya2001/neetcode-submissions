class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        data = {}
        for word in strs:
            key = "".join(sorted(word))
            if key not in data:
                data[key] = []
            data[key].append(word)
        return list(data.values())
        
        


        

        