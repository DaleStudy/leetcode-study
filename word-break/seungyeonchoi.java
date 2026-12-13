/**
Approach
- first: try to backtracking -> maybe timeout by claude
- second: memoization -> remember the result if it(index..end) can be split

TimeComplexity
- O(n^3): (1) the number of canSplit method call can be N
(2) in the method, for-loop can be called N times (3) in the for-loop, substring use N (for copy)
SpaceComplexity
- O(n): create 2 arrays, 1 hash set

 */
class Solution {
    public boolean wordBreak(String s, List<String> wordDict) {
        boolean [] split = new boolean [s.length()]; // split [i] = word(i...j) can be splited.
        boolean [] visited = new boolean [s.length()]; // check already calcuated or not
        Set<String> wordSet = new HashSet(wordDict);
        return canSplit(s,wordSet,0,split, visited);
    }
    public boolean canSplit(String s, Set<String> wordSet, int index, boolean[] split, boolean [] visited) {
        if (index == s.length()) {
            return true;
        }

        if (visited[index]) {
            return split[index];
        }

        visited[index] = true;
        for (int i=0;i<=s.length()-index;i++) { // per i .. i+(0,...end), check can be splited
            String subString = s.substring(index, index+i);
            split[index] = wordSet.contains(subString) && canSplit(s,wordSet, index+i, split, visited); // remember the split possibility
            if (split[index]) { // if find split possibility, then stop
                return true;
            }
        }

        return false;
    }
}
