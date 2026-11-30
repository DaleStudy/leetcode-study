/* 
[2차 풀이]
시간 복잡도(TC): O(n)
공간 복잡도(SC): O(n)
풀이: BFS와 Queue를 이용해, 수평 방향으로 우선하여 탐색한다. Queue는 발견했지만 탐색되지 않은 노드열이다.
*/
class TreeNode {
  val: number
  left: TreeNode | null
  right: TreeNode | null
  constructor(val?: number, left?: TreeNode | null, right?: TreeNode | null) {
    this.val = val === undefined ? 0 : val
    this.left = left === undefined ? null : left
    this.right = right === undefined ? null : right
  }
}

const isQueueEmpty = (queue: TreeNode[]) => queue.length === 0

const maxDepth = (root: TreeNode | null): number => {
  const DEFAULT_VALUE = 0
  if (!root) return DEFAULT_VALUE

  const nodeQueue = [root]
  let depth = 0

  while (!isQueueEmpty(nodeQueue)) {
    const levelSize = nodeQueue.length

    for (let i = 0; i < levelSize; i++) {
      const currentNode = nodeQueue.shift()

      if (currentNode?.left) {
        nodeQueue.push(currentNode.left)
      }

      if (currentNode?.right) {
        nodeQueue.push(currentNode.right)
      }
    }

    depth++
  }

  return depth
}

/* 
[1차 풀이]
시간 복잡도(TC): O(n)
공간 복잡도(SC): O(h) - h는 Tree의 높이
풀이: 재귀 코드를 활용하여, root 기준으로 left/right를 전개하여 풀어나간다. root가 존재하지 않는 기본값은 0으로, Math.max(left, right) 후 추가로 높이 보정치인 1을 더한다.
*/
// const maxDepth = (root: TreeNode | null): number => {
//   const DEFAULT_VALUE = 0

//   if (!root) return DEFAULT_VALUE
//   let leftHeight = maxDepth(root.left)
//   let rightHeight = maxDepth(root.right)

//   return Math.max(leftHeight, rightHeight) + 1
// }
