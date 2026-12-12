"""
N: 트리의 전체 노드 개수
H: 트리의 높이
TC : O(N) 
- DFS를 통해 모든 노드를 한 번씩 방문한다
- 각 노드에서 수행하는 연산은 O(1)이다.
- 따라서 전체 시간 복잡도는 O(N)이다.
SC: O(H) (최악의 경우 O(N))
- 별도의 자료구조를 생성하지 않지만, 재귀 호출로 인해 Call Stack(호출 스택) 공간이 필요하다

"""
class Solution:
    def maxDepth(self, root: TreeNode | None) -> int:
        if not root:
            return 0
        left = self.maxDepth(root.left)

        right = self.maxDepth(root.right)

        return max(left, right) + 1
    
