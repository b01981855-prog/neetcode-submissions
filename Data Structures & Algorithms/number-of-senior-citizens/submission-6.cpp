class Solution {
public:
    int countSeniors(vector<string>& details) {
        int amount = 0;

        for (int i = 0; i < size(details); i++) {
            int index = size(details[i]) - 1;
            char right = details[i][12];
            char left = details[i][11];

            int age = (left - '0') * 10 + (right - '0');
                
            if (age > 60) {
                amount++;
                index = 0;
            }
            else index--;
            }
            return amount;
        }

};