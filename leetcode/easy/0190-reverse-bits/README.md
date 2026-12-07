# Reverse Bits

![Difficulty](https://img.shields.io/badge/Difficulty-Easy-green)

## Problem

Reverse bits of a given 32 bits signed integer.

 

Original
Java
 **Example 1:** 

 **Input:**  n = 43261596

 **Output:**  964176192

 **Explanation:** 

Integer	Binary
43261596	00000010100101000001111010011100
964176192	00111001011110000010100101000000

 **Example 2:** 

 **Input:**  n = 2147483644

 **Output:**  1073741822

 **Explanation:** 

Integer	Binary
2147483644	01111111111111111111111111111100
1073741822	00111111111111111111111111111110

 

 **Constraints:** 

- 0 <= n <= 231 - 2
- n is even.

 

 **Follow up:**  If this function is called many times, how would you optimize it?

## Solution

**Language:** Java  
**Runtime:** 1 ms (beats 93.92%)  
**Memory:** 42.2 MB (beats 21.99%)  
**Submitted:** 2026-12-07T15:48:35.249Z  

```java
class Solution {
    public int reverseBits(int n) {
        int rev = 0;
        for (int i = 0; i < 32; i++) {
            rev = (rev << 1) | (n & 1);
            n >>>= 1;
        }
        return rev;
    }
}
```

---

[View on LeetCode](https://leetcode.com/problems/reverse-bits/)