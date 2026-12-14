// n: Length of the input word or prefix
// N: Total length of all inserted words
//
// Time:
//   insert: O(n)
//   search: O(n)
//   startsWith: O(n)
//
// Space:
//   Trie storage: O(N)
//   Auxiliary space per operation: O(1)
class Node {
private:
    bool is_end = false;
    array<unique_ptr<Node>, 26> children{};

public:
    Node* get(char ch) {
        return children[ch - 'a'].get();
    }

    void add(char ch) {
        children[ch - 'a'] = make_unique<Node>();
    }

    void set_is_ended(bool value) {
        is_end = value;
    }

    bool is_ended() {
        return is_end;
    }
};

class Trie {
private:
    Node root;

    Node* find(const string& word) {
        Node* node = &root;

        for (char ch : word) {
            node = node->get(ch);
            if (!node) return nullptr;
        }

        return node;
    }

public:
    void insert(const string& word) {
        Node* node = &root;

        for (char ch : word) {
            if (!node->get(ch)) {
                node->add(ch);
            }
            node = node->get(ch);
        }

        node->set_is_ended(true);
    }

    bool search(const string& word) {
        Node* node = find(word);
        return node && node->is_ended();
    }

    bool startsWith(const string& prefix) {
        return find(prefix) != nullptr;
    }
};

/**
 * Your Trie object will be instantiated and called as such:
 * Trie* obj = new Trie();
 * obj->insert(word);
 * bool param_2 = obj->search(word);
 * bool param_3 = obj->startsWith(prefix);
 */
