impl Solution {
    pub fn two_sum(numbers: Vec<i32>, target: i32) -> Vec<i32> {
        let mut left = 0;
        let mut right = numbers.len() - 1;
        let mut res: Vec<i32> = Vec::new();

        while left < right {
            let mut sum = numbers[left] + numbers[right];
            if sum == target {
                res.push((left + 1) as i32);
                res.push((right + 1) as i32);
                break;
            }
            else if sum > target {
                right = right - 1;
            }
            else {
                left = left + 1;
            }
        }
        return res;
    }
}