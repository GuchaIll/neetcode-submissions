class Solution:
    def numSubarrayProductLessThanK(self, nums: List[int], k: int) -> int:
        if k <= 1:
            return 0
            
        l = 0
        total_products = 0
        running_products = 1
        
        for r in range(len(nums)):
            running_products *= nums[r]
            
            # Shrink until product is strictly less than k
            while l <= r and running_products >= k:
                running_products //= nums[l]
                l += 1
                
            # Counts all valid subarrays ending at r (including single element nums[r])
            total_products += r - l + 1

        return total_products