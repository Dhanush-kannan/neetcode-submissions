class Solution:
    def hasDuplicate(self, nums: List[int]) -> bool:
        freq={}
        for i in nums:
            freq[i]=freq.get(i,0)+1

        for num,count in freq.items():
            if count>1:
                return True
            
        return False
