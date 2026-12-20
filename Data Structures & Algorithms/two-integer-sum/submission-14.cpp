class Solution {
public:
    vector<int> twoSum(vector<int>& nums, int target) {
        vector<int> res;
        
        for (int i = 0; i < size(nums) - 1; i++) {

            int right = size(nums) - 1;
            
            while (right > i) {
                int sum = nums[i] + nums[right];
                if (sum == target) {
                    res.push_back(i);
                    res.push_back(right);
                    break;
                }
                else right--;
            }
        }
        return res;
    }
};