class Solution {
public:
    int heightChecker(vector<int>& heights) {
        vector<int> expected = heights;
        std::sort(expected.begin(), expected.end());
        int res = 0;

        for (int i = 0; i < size(heights); i++) {
            if (heights[i] != expected[i]) {
                res++;
            }
        }
    return res;
    }
};