// n: Number of prices
// Time: O(n)
// Space: O(1)
class Solution {
public:
    int maxProfit(vector<int>& prices) {    
        int min_price = INT_MAX;
        int max_profit = 0;
        for(int price: prices) {
            if(min_price > price) {
                min_price = price;
            } else {
                max_profit = max(max_profit, price - min_price);
            }
        }

        return max_profit;
    }
};
