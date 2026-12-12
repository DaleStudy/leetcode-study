# TC: O(R * C * L * 3^L), R은 board의 row, C는 board의 column, L은 word의 길이 
# SC: O(L^2), word의 길이만큼 stack에 저장
# 풀이
#   1. 백트래킹을 사용하여, 선택한 요소의 상하좌우를 비교하며 word를 만들 수 있는지 확인한다.
# 주의사항
# - 선택한 요소의 상하좌우를 비교할 때 같은 문자에 따라 성공/실패가 갈릴 수 있으므로 판단할 수 있는 장치를 마련해줘야 한다.
class Solution:
    def exist(self, board: list[list[str]], word: str) -> bool:
        for row in range(len(board)):
            for column in range(len(board[row])):
                if board[row][column] != word[0]:
                    continue

                stack = [(row, column, 1, {(row, column)})]

                while stack:
                    cur_row, cur_column, i, visited = stack.pop()

                    if i == len(word):
                        return True

                    # left
                    if cur_column - 1 >= 0 and board[cur_row][cur_column - 1] == word[i] and (cur_row, cur_column - 1) not in visited:
                        stack.append((cur_row, cur_column - 1, i + 1, visited | {(cur_row, cur_column - 1)}))
                    # right
                    if cur_column + 1 < len(board[cur_row]) and board[cur_row][cur_column + 1] == word[i] and (cur_row, cur_column + 1) not in visited:
                        stack.append((cur_row, cur_column + 1, i + 1, visited | {(cur_row, cur_column + 1)}))
                    # above
                    if cur_row - 1 >= 0 and board[cur_row - 1][cur_column] == word[i] and (cur_row - 1, cur_column) not in visited:
                        stack.append((cur_row - 1, cur_column, i + 1, visited | {(cur_row - 1, cur_column)}))
                    # below
                    if cur_row + 1 < len(board) and board[cur_row + 1][cur_column] == word[i] and (cur_row + 1, cur_column) not in visited:
                        stack.append((cur_row + 1, cur_column, i + 1, visited | {(cur_row + 1, cur_column)}))

        return False
