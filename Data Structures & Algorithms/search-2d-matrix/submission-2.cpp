class Solution {
public:
    bool searchMatrix(vector<vector<int>>& matrix, int target) {
        for (int i; i < size(matrix); i++) {
            int left = 0;
            int right = size(matrix[i]) - 1;

            while (left <= right) {
                if (matrix[i][left] == target) {
                    return true;
                }
                if (matrix[i][right] == target) {
                    return true;
                }
                left += 1;
                right -= 1;
             }
        
        }
    return false;
    }
};
