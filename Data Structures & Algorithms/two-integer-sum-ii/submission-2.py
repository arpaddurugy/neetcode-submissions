class Solution:
    def twoSum(self, numbers: List[int], target: int) -> List[int]:
        finallist=[]
        for x in range(len(numbers)):
            a=target-numbers[x]
            l=x+1
            r=len(numbers)-1

            while l<=r:
                mid=(l+r)//2
                if a==numbers[mid]:
                    finallist.append(x+1)
                    finallist.append(mid+1)
                    return finallist
                elif a>numbers[mid]:
                    l=mid+1
                else:
                    r=mid-1
        return finallist