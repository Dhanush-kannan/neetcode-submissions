class Solution:
    def majorityElement(self, nums: List[int]) -> int:
        freq={}
        for i in nums:
            freq[i]=freq.get(i,0)+1
        
        for num,count in freq.items():
            if count> len(nums)//2:
                return num