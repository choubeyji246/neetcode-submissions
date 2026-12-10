class Solution:
    def twoSum(self, numbers: List[int], target: int) -> List[int]:
        dic={}
        for idx, ele in enumerate(numbers):
            second = target - ele
            if second in dic:
                return [dic[second]+1, idx+1]
            dic[ele]=idx 


        