class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        length_s = len(s)
        length_t = len(t)
        s_list = list(s)
        t_list = list(t)
       
        if length_s != length_t:
            return False
            
        else:
            for i in range(length_s):
                if s[i] not in t_list:
                    return False
                for j in range(length_t):
                    if s[i]==t[j]:
                        index_t = t_list.index(s[i])
                        t_list.pop(index_t)
                        break
                        
            if len(t_list) == 0 :
                return True
            else :
                return False


