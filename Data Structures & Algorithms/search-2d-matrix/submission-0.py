class Solution:
    def searchMatrix(self, matrix: List[List[int]], target: int) -> bool:
        left = 0
        right = len(matrix) - 1
        while left <= right:
            mid = (left + right) // 2
            if target < matrix[mid][0]:
                right = mid - 1
            elif target > matrix[mid][-1]:
                left = mid + 1
            else: # target is in the range of middle row
                col_left = 0
                col_right = len(matrix[mid]) - 1
                while col_left <= col_right:
                    col_mid = (col_left + col_right) // 2
                    if matrix[mid][col_mid] == target:
                        return True
                    elif matrix[mid][col_mid] < target:
                        col_left = col_mid + 1
                    else:
                        col_right = col_mid - 1
                return False
        return False