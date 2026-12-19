// n: word length
// m: total length of inserted words
// Time: addWord O(n), search O(n) (at most 2 dots)
// Space: Trie O(m), search O(n)
class Node {
private:
    unique_ptr<Node> children[26];
    bool is_end = false;

public:
    Node* get(char ch) {
        return children[ch - 'a'].get();
    }

    Node* add(char ch) {
        auto& child = children[ch - 'a'];

        if (!child) {
            child = make_unique<Node>();
        }

        return child.get();
    }

    const auto& getChildren() const {
        return children;
    }

    bool isEnd() const {
        return is_end;
    }

    void setIsEnd() {
        is_end = true;
    }
};

class WordDictionary {
private:
    unique_ptr<Node> root = make_unique<Node>();

public:
    WordDictionary() = default;

    void addWord(string word) {
        Node* node = root.get();

        for (char ch : word) {
            node = node->add(ch);
        }

        node->setIsEnd();
    }

    bool search(string word) {
        auto dfs = [&](auto&& self, Node* node, int i) -> bool {
            if (!node) return false;
            if (i == word.size()) return node->isEnd();

            if (word[i] == '.') {
                for (const auto& child : node->getChildren()) {
                    if (child && self(self, child.get(), i + 1)) {
                        return true;
                    }
                }

                return false;
            }

            return self(self, node->get(word[i]), i + 1);
        };

        return dfs(dfs, root.get(), 0);
    }
};
