class Solution:
    def majorityElement(self, nums: List[int]) -> List[int]:
        n= len(nums)
        l= n/3
        count= Counter(nums)
        res= []
        for key in count:
            if count[key]> l:
                res.append(key)
        return res