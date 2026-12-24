class Solution:
    def maxArea(self, height: list[int]) -> int:
        """
        - array height of length n
        - n vertical lines drawn such that the two endpoints of the ith line are (i, 0) and (i, height[i])
        1.brute force: time O(n^2), space O(1)
        max_area=0
        for i in range(len(height)-1):
            for j in range(i+1,len(height)):
                cur_height=min(height[i],height[j])
                cur_width=j-i
                max_area=max(max_area,cur_height*cur_width)
        return max_area
        2. use 2 pointers, and move the shorter line pointer because we might find a taller line that compensates for the reduced width

        """
        n=len(height)
        left=0
        right=n-1
        max_area=0
        while left<right:
            cur_width=right-left
            cur_height=min(height[left],height[right])
            max_area=max(max_area,cur_width*cur_height)
            if height[left]<height[right]:
                left+=1
            else:
                right-=1
        return max_area
        #time: O(n), space: O(1)
       

     
        