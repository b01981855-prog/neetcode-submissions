class Solution {
public:
    bool canPlaceFlowers(vector<int>& flowerbed, int n) {
        int flowersPlanted = 0;
        
        for (int i = 0; i < size(flowerbed); i++) {
            
            if (i == 0 && size(flowerbed) > 1) {
                if (flowerbed[i + 1] == 0 && flowerbed[i] == 0) {
                    flowerbed[i] = 1;
                    flowersPlanted += 1;
                }
            }
            if (flowerbed[i] == 0 && size(flowerbed) <= 1) {
                flowerbed[i] = 1;
                flowersPlanted += 1;
                }
            
            if (size(flowerbed) > 1 && i == size(flowerbed) - 1) {
                if (flowerbed[i - 1] == 0 && flowerbed[i] == 0) {
                    flowerbed[i] = 1;
                    flowersPlanted += 1;
                }
            }
            if (i != 0 && i < size(flowerbed) - 1) {
                if (flowerbed[i - 1] == 0 && flowerbed[i + 1] == 0 and flowerbed[i] == 0) {
                    
                    flowerbed[i] = 1;
                    flowersPlanted += 1;
                }
            }
        
        if (flowersPlanted == n || n == 0) {
            return true;
        }
        
        }
    return false;
    }
};