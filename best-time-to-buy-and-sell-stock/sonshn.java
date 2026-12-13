/**
 * 시간 복잡도: O(n)
 * 공간 복잡도: O(1)
 */
class Solution {
    public int maxProfit(int[] prices) {
        int minPrice = Integer.MAX_VALUE; // 지금까지 본 가장 낮은 가격
        int maxProfit = 0;                // 이익을 낼 수 없으면 0 반환

        for (int price : prices) {
            // 더 싼 가격이 나오면 매수 시점 갱신
            minPrice = Math.min(minPrice, price);

            // 오늘 팔았을 때의 이익과 기존 최대 이익 비교
            maxProfit = Math.max(maxProfit, price - minPrice);
        }

        return maxProfit;
    }
}
