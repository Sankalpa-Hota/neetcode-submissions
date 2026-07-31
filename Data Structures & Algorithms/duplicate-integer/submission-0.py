class Solution:
    def hasDuplicate(self, nums: List[int]) -> bool:
        list = nums
        for i in range(len(list)) :
            for j in range(len(list)):
                if list[i]==list[j]:
                    if i != j:
                        return True
                        break
                
        return False