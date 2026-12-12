// Time: O(logn)
// Space: O(1)
class Solution {
public:
    int findMin(vector<int>& nums) {
        int l = 0, r = nums.size() - 1;
        int best = 1000000;
        
        while (l <= r) {
            int mid = (l + r) / 2;
            best = min(best, nums[mid]);

            if(nums[mid] > nums[r]) {
                l = mid + 1;
            } else if(nums[l] > nums[mid]){
                r = mid - 1;
            } else{
                best = min(best, nums[l]);
                break;
            }
        }

        return best;
    }
};
