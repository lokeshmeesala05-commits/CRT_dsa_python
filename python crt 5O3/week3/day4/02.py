#79. Word Search
class Solution:
    def exist(self, board: list[list[str]], word: str) -> bool:
        def solve(i,j,idx):
            if i>=n or j>=m or i<0 or j<0 or board[i][j]!=word[idx]:
                return False
            idx=idx+1
            if idx==len(word):
                return True
            temp=board[i][j]    
            board[i][j]='#'
            found=solve(i+1,j,idx) or solve(i,j-1,idx) or solve(i,j+1,idx) or solve(i-1,j,idx)
            board[i][j]=temp
            return found
        n=len(board)
        m=len(board[0])    
        for i in range(n):
            for j in range(m):
                if solve(i,j,0):
                    return True    
        return False    