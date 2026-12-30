class Solution:
    def searchMatrix(self, matrix: List[List[int]], target: int) -> bool:
        rows,cols = len(matrix), len(matrix[0])
        top = 0
        bot = rows-1
        while top<=bot:
            mid = (top + bot)//2
            if target < matrix[mid][0]:
                bot = mid-1
            elif target > matrix[mid][-1]:
                top = mid +1
            else:
                break
        if not(top <=bot):
            return False
        l,r=0, cols-1
        nested_row=(top+bot)//2
        while l<=r:
            nested_mid = (l+r)//2
            if target < matrix[nested_row][nested_mid]:
                r= nested_mid -1
            elif target > matrix[nested_row][nested_mid]:
                l = nested_mid+1
            else:
                return True
        return False

        