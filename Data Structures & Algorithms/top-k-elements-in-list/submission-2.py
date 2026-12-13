class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        
        counter=Counter(nums)

        ans=[]
        s=sorted(counter.items(), key=lambda x: x[1] , reverse=True)

        temp=[]
        a=0
        for i in s:
            if a<k:
                temp.append(i[0])
                a+=1
            else:
                break
        return temp