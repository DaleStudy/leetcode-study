/*
시간 복잡도: O(n + m): n: 노드의 개수, m: 간선의 개수
공간 복잡도: O(n): n: 노드의 개수
풀이 기법: BFS + Map 기법. BFS를 이용하여 그래프를 순회하면서, 각 노드를 Map에 저장하고, 이미 방문한 노드는 건너뛰는 방식으로 문제를 해결함.
원리: BFS를 이용하여 그래프를 순회하면서, 각 노드를 Map에 저장하고, 이미 방문한 노드는 건너뛰며, 각 노드의 이웃 노드를 큐에 추가하여 순회함. 최종적으로 Map에 저장된 노드들을 반환함.
*/
class _Node {
  val: number
  neighbors: _Node[]

  constructor(val?: number, neighbors?: _Node[]) {
    this.val = val === undefined ? 0 : val
    this.neighbors = neighbors === undefined ? [] : neighbors
  }
}

const cloneGraph = (node: _Node | null): _Node | null => {
  if (!node) return null

  const clones = new Map<_Node, _Node>()
  clones.set(node, new _Node(node.val))

  const queue: _Node[] = [node]

  while (queue.length > 0) {
    const current = queue.shift()!
    for (const neighbor of current.neighbors) {
      // Clone neighbor if not already cloned
      if (!clones.has(neighbor)) {
        clones.set(neighbor, new _Node(neighbor.val))
        queue.push(neighbor)
      }
      // Wire up the cloned neighbor
      clones.get(current)!.neighbors.push(clones.get(neighbor)!)
    }
  }

  const answerNode: _Node = clones.get(node)!
  return answerNode
}
