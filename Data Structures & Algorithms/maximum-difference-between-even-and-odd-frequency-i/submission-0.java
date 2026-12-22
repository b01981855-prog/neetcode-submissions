class Solution {
    public int maxDifference(String s) {
        HashMap<Character, Integer> seen = new HashMap<>();

        for (int i = 0; i < s.length(); i++) {
            seen.put(s.charAt(i), seen.getOrDefault(s.charAt(i), 0) + 1); 
            }
            
        int maxOddValue = 0;
        int minEvenValue = Integer.MAX_VALUE;

        for (int count : seen.values()) {
            if (count % 2 != 0) {
                maxOddValue = Math.max(maxOddValue, count);
            }
            else {
                minEvenValue = Math.min(minEvenValue, count);
            }
        }
    return maxOddValue - minEvenValue;
    }
}