class Solution:
    def longestCommonPrefix(self, strs: List[str]) -> str:
        listset=set()
        finallist=[]
        i=0
        minlength=200
        for x in strs:
            if len(x)<minlength:
                    minlength=len(x)

        while i<minlength:
            for x in strs:
                
                if x:
                    listset.add(x[i])
            if len(listset)>1:            
                return "".join(finallist)
            i+=1
            finallist.append(list(listset)[0])
            listset.clear()
        return "".join(finallist)


        