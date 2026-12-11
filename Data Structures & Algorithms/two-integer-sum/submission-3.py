class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        # hashmap -> number : index
        # iterate through nums
            # if target - number is in hashmap -> return indices
            # if target - number is not in hashmap -> add to hashmap

        visited = {}

        for i, n in enumerate(nums):
            if target - n in visited:
                return [visited[target - n], i]
            visited[n] = i
        return