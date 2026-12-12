/**
 * Definition for a binary tree node.
 * struct TreeNode {
 *     int val;
 *     TreeNode *left;
 *     TreeNode *right;
 *     TreeNode() : val(0), left(nullptr), right(nullptr) {}
 *     TreeNode(int x) : val(x), left(nullptr), right(nullptr) {}
 *     TreeNode(int x, TreeNode *left, TreeNode *right) : val(x), left(left), right(right) {}
 * };
 */
 // Time: O(n)
 // Space: O(n)
class Solution {
public:
    int maxDepth(TreeNode* root) {
        return dfs(root, 0);
    }

private:
    int dfs(TreeNode* node, int depth) {        
        if(!node) return depth;
        depth = depth + 1;
        return max(dfs(node->left, depth), dfs(node->right, depth));
    }
};
