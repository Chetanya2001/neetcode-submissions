class Solution:
    def sortPeople(self, names: List[str], heights: List[int]) -> List[str]:
        for i in range(len(heights)-1):
            for j in range(i+1,len(heights)):
                if heights[j] > heights[i]:
                    heights[j], heights[i] = heights[i], heights[j]
                    names[i] , names[j] = names[j], names[i]
        return names
         
        