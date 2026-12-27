class Solution:
    def twoSum(self, numbers: List[int], target: int) -> List[int]:
        seen=defaultdict(list)
        for i in range(len(numbers)):
            needed=target-numbers[i]
            if seen[needed]:
                return [seen[needed],i+1]
            seen[numbers[i]]=i+1
        return []