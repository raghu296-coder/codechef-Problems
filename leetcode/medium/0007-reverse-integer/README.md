# Reverse Integer

![Difficulty](https://img.shields.io/badge/Difficulty-Medium-yellow)

## Problem

Given a signed 32-bit integer `x`, return `x` *with its digits reversed*. If reversing `x` causes the value to go outside the signed 32-bit integer range `[-231, 231 - 1]`, then return `0`.

 **Assume the environment does not allow you to store 64-bit integers (signed or unsigned).** 

 

Original
Java
 **Example 1:** 

```
Input:int x = 123;Output: 321

```

 **Example 2:** 

```
Input:int x = -123;Output: -321

```

 **Example 3:** 

```
Input:int x = 120;Output: 21

```

 

 **Constraints:** 

- -231 <= x <= 231 - 1

## Solution

**Language:** Java  
**Runtime:** 2 ms (beats 52.30%)  
**Memory:** 42.4 MB (beats 26.64%)  
**Submitted:** 2026-12-07T10:34:17.302Z  

```java
class Solution {
    public int reverse(int x) {
        int rev = 0;

        while (x != 0) {
            int d = x % 10;
            x /= 10;

           
            if (rev > Integer.MAX_VALUE / 10 || (rev == Integer.MAX_VALUE / 10 && d > 7)) {
                return 0;
            }
          
            if (rev < Integer.MIN_VALUE / 10 || (rev == Integer.MIN_VALUE / 10 && d < -8)) {
                return 0;
            }

            rev = rev * 10 + d;
        }

        return rev;
    }
}
```

---

[View on LeetCode](https://leetcode.com/problems/reverse-integer/)