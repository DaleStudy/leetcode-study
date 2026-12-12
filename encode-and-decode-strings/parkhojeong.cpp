// n: Number of strs
// k: maximum length of a str
// Time
// encode, decode: O(n * k)
// Auxiliary Space
// encode, decode: O(k)
class Codec {
public:

    // Encodes a list of strings to a single string.
    string encode(vector<string>& strs) {
        string encoded;

        for(string str: strs) {
            string len = format("{:03}", str.size());
            encoded += len + str;
        }

        return encoded;
    }

    // Decodes a single string to a list of strings.
    vector<string> decode(string s) {
        vector<string> strs;

        int i = 0;
        while (i < s.size()) {
            int len = stoi(s.substr(i, 3));
            string str = s.substr(i + 3, len);
            strs.push_back(str);

            i += 3 + len; 
        }

        return strs;
    }
};

// Your Codec object will be instantiated and called as such:
// Codec codec;
// codec.decode(codec.encode(strs));
