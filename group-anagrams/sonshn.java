/**
 * n: 문자열의 개수, k: 문자열의 최대 길이
 * 시간 복잡도: O(n * k log k)
 * 공간 복잡도: O(n * k)
 */
class Solution {
    public List<List<String>> groupAnagrams(String[] strs) {
        Map<String, List<String>> groups = new HashMap<>();

        for (String str : strs) {
            // 문자를 정렬해 애너그램 공통 키 생성
            char[] chars = str.toCharArray();
            Arrays.sort(chars);
            String key = new String(chars);

            // 키가 없으면 새 리스트를 만든 뒤 원래 문자열 추가
            groups.computeIfAbsent(key, k -> new ArrayList<>()).add(str);
        }

        // map의 값들(각 애너그램 그룹)을 리스트로 변환
        return new ArrayList<>(groups.values());
    }
}
