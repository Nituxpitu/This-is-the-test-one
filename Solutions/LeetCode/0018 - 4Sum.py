# Problem: 18 - 4Sum
# Link: https://leetcode.com/problems/4sum/

class Solution(object):
    def fourSum(self, nums, target):
        nums.sort()
        z = 0
        pums = []
        
        while z < len(nums) - 3:
            # Skip duplicate values for z
            if z > 0 and nums[z] == nums[z - 1]:
                z = z + 1
                continue
                
            i = len(nums) - 1
            while i > z + 2:
                # Skip duplicate values for i
                if i < len(nums) - 1 and nums[i] == nums[i + 1]:
                    i = i - 1
                    continue
                    
                # Reset k and n for the current z and i
                k = z + 1
                n = i - 1
                
                while k < n:
                    total = nums[i] + nums[z] + nums[k] + nums[n]
                    
                    if total == target:
                        l = [nums[i], nums[z], nums[k], nums[n]]
                        pums.append(l)
                        k = k + 1
                        n = n - 1
                        
                        # Skip duplicate values for k and n
                        while k < n and nums[k] == nums[k - 1]:
                            k = k + 1
                        while k < n and nums[n] == nums[n + 1]:
                            n = n - 1
                            
                    elif total < target:
                        k = k + 1
                    else:
                        n = n - 1
                        
                i = i - 1
            z = z + 1
            
        return pums
