class Solution:
    def minimumDeletions(self, s: str) -> int:
        b_count = 0
        min_op = 0
        for i in s:
            if i == 'b':
                b_count += 1
            else:
                min_op = min(min_op + 1, b_count)

        return min_op


'''
Example 1:

Input: s = "aababbab"
Output: 2
Explanation: You can either:
Delete the characters at 0-indexed positions 2 and 6 ("aababbab" -> "aaabbb"), or
Delete the characters at 0-indexed positions 3 and 6 ("aababbab" -> "aabbbb").
Example 2:

Input: s = "bbaaaaabb"
Output: 2
Explanation: The only solution is to delete the first two characters.
 
'''
