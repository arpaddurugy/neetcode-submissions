class Solution:
    def searchMatrix(self, matrix: List[List[int]], target: int) -> bool:
        start=0
        end=len(matrix)
        row=0
        while start<end:
            mid=(end+start)//2
            if matrix[mid][0]<=target and matrix[mid][len(matrix[mid]) - 1]>=target:
                row=mid
                break
            elif matrix[mid][len(matrix[mid]) - 1]<target:
                start=mid+1
            else:
                end=mid
        start2=0
        end2=len(matrix[row])
        while start2 < end2:
            mid2 = (start2 + end2) // 2
            if matrix[row][mid2] == target:
                return True
            elif matrix[row][mid2] > target:
                end2 = mid2           
            else:
                start2 = mid2 + 1      
        return False

        