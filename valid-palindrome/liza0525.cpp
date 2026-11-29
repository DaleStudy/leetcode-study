// TC: O(n) - s의 길이에 비례하여 탐색 시간이 걸림
// SC: O(1) - left, right 변수 이외의 자료구조를 사용하지 않음
class Solution {
public:
    bool isPalindrome(string s) {
        // two pointer로 풀기 위해 left, right 초기 값을 설정(각 문자열의 양 끝 index)
        int left = 0;
        int right = s.size() - 1;

        // left가 right보다 작을 때만 루프를 돈다.
        while (left < right) {
            // alphanumeric 문자가 나올 때까지 index를 옮긴다.
            // left와 right 각각 while문으로 확인
            while (left < right && !isalnum(s[left])) {
                left++;
            }
            while (left < right && !isalnum(s[right])) {
                right--;
            }

            // alphanumeric할 때 두 문자를 비교한다(lowercase로 비교)
            if (tolower(s[left]) != tolower(s[right])) {
                return false;
            }

            // 비교가 끝난 후에는 다음 루프를 위해 left와 right를 하나씩 옮겨준다.
            left++;
            right--;
        }
        return true;
    }
};
