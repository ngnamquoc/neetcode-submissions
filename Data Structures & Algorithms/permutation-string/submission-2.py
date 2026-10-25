class Solution:
    def checkInclusion(self, s1: str, s2: str) -> bool:
        """
        the substring could be not unique and contains duplicate chars such as "aab"
        assume s1 is always the substring of s2

        s1=abc
        s2=lecabee
        Iterating s2 and find all substring with len(s1)
        substring with length 3: lec, eca,cab,abe,bee
        Iterating each substring and check if it's a permutation of s1
        1.brute force approach: O(n*m) where we rebuild freq dict 

        "dcda"
         l r    
        s1=adc
        s2=dcda
        """
        n=len(s1) #2
        left=0
        right=n-1#1
        s1_char_freq={}
        s2_char_freq={}
        #track char freq of s1
        for char in s1:
            s1_char_freq[char]=s1_char_freq.get(char,0)+1
        print(s1_char_freq)
        #track char freq of s2
        print(s2[:len(s1)])
        for char in s2[:len(s1)]:
            s2_char_freq[char]=s2_char_freq.get(char,0)+1
        print(s2_char_freq)
        if s1_char_freq==s2_char_freq:
            return True

        #case s2 length is bigger than s1
        """
        "dcda"
          l r    
        s1=adc
        s2=dcda
        """
        while right+1<len(s2):
            left+=1
            right+=1
            #remove left most
            if s2_char_freq[s2[left-1]]==1:
                del s2_char_freq[s2[left-1]]
            else:
                s2_char_freq[s2[left-1]]-=1

            #add new right most
            s2_char_freq[s2[right]]=s2_char_freq.get(s2[right],0)+1
            print(s2_char_freq)
            if s1_char_freq==s2_char_freq:
                return True
        return False



        