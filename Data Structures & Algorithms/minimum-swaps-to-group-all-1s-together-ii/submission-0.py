class Solution:
    def minSwaps(self, nums: List[int]) -> int:
        k = nums.count(1)
        n = len(nums)

        if k==0 or k==n:
            return 0

        zeros = nums[:k].count(0)
        min_swap = zeros

        for start in range(1,n):
            if nums[start-1] == 0:
                zeros-=1
            if nums[(start+k-1)%n] == 0:
                zeros+=1
            
            min_swap = min(min_swap, zeros)
        
        return min_swap

        

        
