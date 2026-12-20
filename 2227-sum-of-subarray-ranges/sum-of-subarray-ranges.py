class Solution:

    def NGE(self, nums: List[int]) -> int:
        n = len(nums)
        ans = [n] * n
        stack =[]

        for i in range(n - 1, -1, -1):
            while stack and nums[stack[-1]] <= nums[i]:
                stack.pop()
            ans[i] = stack[-1] if stack else n
            stack.append(i)
        return ans
      
    def NSE(self, nums: List[int]) -> int:
        n = len(nums)
        ans = [n] * n
        stack =[]

        for i in range(n - 1, -1, -1):
            while stack and nums[stack[-1]] >= nums[i]:
                stack.pop()
            ans[i] = stack[-1] if stack else n
            stack.append(i)
        return ans
      
    def PGE(self, nums: List[int]) -> int:
        n = len(nums)
        ans = [-1] * n
        stack =[]

        for i in range(n):
            while stack and nums[stack[-1]] < nums[i]:
                stack.pop()
            ans[i] = stack[-1] if stack else -1
            stack.append(i)
        return ans
      
    def PSE(self, nums: List[int]) -> int:
        n = len(nums)
        ans = [-1] * n
        stack =[]

        for i in range(n):
            while stack and nums[stack[-1]] > nums[i]:
                stack.pop()
            ans[i] = stack[-1] if stack else -1
            stack.append(i)
        return ans
      

    def subArrayRanges(self, nums: List[int]) -> int:
        n = len(nums)

        nge = self.NGE(nums)
        pge = self.PGE(nums)
        nse = self.NSE(nums)
        pse = self.PSE(nums)

        ans = 0 

        for i in range(n):
            left_max = i - pge[i]
            right_max = nge[i] - i
            max_contri = nums[i] * left_max * right_max

            left_min = i - pse[i]
            right_min = nse[i] - i
            min_contri = nums[i] * left_min * right_min
            
            ans += max_contri - min_contri

        return ans        