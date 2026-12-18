class Solution {
public:
    int longestMonotonicSubarray(vector<int>& nums) {
        
        int lengthIncreasing = 1;
        int lengthDecreasing = 1;
        int maxLengthIncreasing = lengthIncreasing;
        int maxLengthDecreasing = lengthDecreasing;
        int maxLength = 0;

        for (int i = 1; i < size(nums); i++) {
            if (nums[i] > nums[i - 1]) {
                lengthIncreasing += 1;
            }
            else {
                lengthIncreasing = 1;
            }

            if (nums[i] < nums[i - 1]) {
                lengthDecreasing += 1;
            }
            else {
                lengthDecreasing = 1;
            }

            if (lengthIncreasing > maxLengthIncreasing) {
                maxLengthIncreasing = lengthIncreasing;
            }
            if (lengthDecreasing > maxLengthDecreasing) {
                maxLengthDecreasing = lengthDecreasing;
            }
        }

        if (maxLengthIncreasing > maxLengthDecreasing) {
            maxLength = maxLengthIncreasing;
        }
        else {
            maxLength = maxLengthDecreasing;
        }
    return maxLength;
    }
};