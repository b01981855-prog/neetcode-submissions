class Solution {
public:
    int numIdenticalPairs(vector<int>& nums) {
        
        int goodPair = 0;

        for (int i = 0; i < size(nums); i++) {
            int right = size(nums) - 1;

            while (i < right) {
                if (nums[i] == nums[right]) {
                    goodPair++;
                }
                right--;
            }
        }
    return goodPair;
    }
};