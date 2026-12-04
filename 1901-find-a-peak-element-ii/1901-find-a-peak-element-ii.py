class Solution:
    def findPeakGrid(self, mat: list[list[int]]) -> list[int]:
        top, bottom = 0, len(mat) - 1

        while top < bottom:
            mid = (top + bottom) // 2
            col = mat[mid].index(max(mat[mid]))

            if mat[mid][col] > mat[mid + 1][col]:
                bottom = mid
            else:
                top = mid + 1

        col = mat[top].index(max(mat[top]))
        return [top, col]