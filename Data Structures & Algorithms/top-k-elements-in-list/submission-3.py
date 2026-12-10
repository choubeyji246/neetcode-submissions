class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        count = {}
        count_list = [[] for i in range(len(nums) + 1)]
        for i in nums:
            if i in count:
                count[i]+=1
            else:
                count[i] = 1
        for n,v in count.items():
            count_list[v].append(n)
        res = []
        for i in range(len(count_list)-1, 0, -1):
            for j in count_list[i]:
                res.append(j)
                if len(res) == k:
                    return res 