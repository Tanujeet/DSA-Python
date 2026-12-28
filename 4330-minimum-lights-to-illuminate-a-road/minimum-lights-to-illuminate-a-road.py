class Solution:
    def minLights(self, lights: list[int]) -> int:
      n = len(lights)
      intervals = []
      for i in range(n):
         if lights[i] > 0:
             left = max(0,i - lights[i])
             right = min(n-1,i + lights[i])
             intervals.append((left,right))


      intervals.sort()

      cnt =0 
      pos = 0 
      idx = 0 


      while pos <n :
          farthest = -1
          while idx < len(intervals)  and intervals[idx][0] <= pos:
                farthest = max(farthest, intervals[idx][1])
                idx += 1
          if  farthest >= pos:
                pos  = farthest + 1
          else:
            bulb_pos = min(pos + 1 ,n -1)
            cnt += 1
            pos  = bulb_pos +2
      return cnt