// n: Length of s
//
// Time: O(n)
// Space: O(n)
class Solution {
public:
    bool isValid(string s) {
        unordered_map<char, char> m = {
            {']','[' }, {')', '('}, {'}', '{'}
        };

        stack<char> st;
        for(char ch: s) {
            if(m.contains(ch)) {
                if(st.empty() || m[ch] != st.top()) {
                    return false;
                }
                
                st.pop();
            }else{
                st.push(ch);
            }
        }

        return st.empty();
    }
};
