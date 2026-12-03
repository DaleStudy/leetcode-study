"""
M: 행의 개수
N: 열의 개수
L: 단어의 길이
TC: O(M * N * 3^L)
SC: O(L)

"""
class Solution:
    def exist(self, board: list[list[str]], word: str) -> bool:
        M = len(board)
        N = len(board[0])
        L = len(word)

        def dfs(x, y, index):
            if index == L:
                return True

            if not (0 <= x < M and 0 <= y < N):
                return False
            if board[x][y] != word[index]:
                return False

            # 기존 문자 저장하고 방문 처리
            temp = board[x][y]
            board[x][y] = '#'

            found = False
            # found = (dfs(x + 1, y, index + 1) or dfs(x - 1, y, index + 1) 
            #          or dfs(x, y + 1, index + 1) or dfs(x, y - 1, index + 1))
            for dx, dy in [(1, 0), (-1, 0), (0, 1), (0, -1)]:
                nx, ny = x + dx, y + dy
                if dfs(nx, ny, index + 1):
                    found = True
                    break

            # 기존 문자 복구
            board[x][y] = temp

            return found

        for i in range(M):
            for j in range(N):
                if dfs(i, j, 0):
                    return True

        return False
