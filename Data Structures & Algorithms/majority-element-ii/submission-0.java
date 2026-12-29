class Solution {
    public List<Integer> majorityElement(int[] nums) {
    HashMap<Integer, Integer> seen = new HashMap<>();
    List<Integer> results = new ArrayList<>();

    for (int i = 0; i < nums.length; i++) {
        seen.put(nums[i], seen.getOrDefault(nums[i], 0) + 1);
        if (seen.get(nums[i]) > nums.length / 3 && !results.contains(nums[i])) {
            results.add(nums[i]);
        }  
    }
    return results;
    }
}