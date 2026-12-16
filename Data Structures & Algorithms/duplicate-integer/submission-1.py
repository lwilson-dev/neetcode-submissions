class Solution:
    def hasDuplicate(self, nums: List[int]) -> bool:
        listNums = set()
        hasOne = False
        for num in nums:
            if num in listNums:
                hasOne = True
            else: 
                listNums.add(num)
        return hasOne
        