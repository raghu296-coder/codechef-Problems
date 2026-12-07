# Reverse Integer

![Difficulty](https://img.shields.io/badge/Difficulty-Medium-yellow)

## Problem

Given a signed 32-bit integer `x`, return `x` *with its digits reversed*. If reversing `x` causes the value to go outside the signed 32-bit integer range `[-231, 231 - 1]`, then return `0`.

 **Assume the environment does not allow you to store 64-bit integers (signed or unsigned).** 

 

Original
Java
 **Example 1:** 

```
Input: x = 123
Output: 321

```

 **Example 2:** 

```
Input: x = -123
Output: -321

```

 **Example 3:** 

```
Input: x = 120
Output: 21

```

 

 **Constraints:** 

- -231 <= x <= 231 - 1

## Solution

**Language:** Java  
**Runtime:** 0 ms  
**Memory:** 41.5 MB  
**Submitted:** 2026-12-07T10:01:33.072Z  

```java
class Solution {
    public int reverse(int x) {
        int sum=0;
        int temp=x;
        if(x>0){

        
        while(x>0){
            int d=x%10;
            sum=sum*10+d;
            x=x/10;

        }
      
        return sum;
        }else{
             while(x<0){
            int d=x%10;
            sum=sum*10+d;
            x=x/10;
        }
        int s=(sum);
        return s;
        }
    }
}
```

---

[View on LeetCode](https://leetcode.com/problems/reverse-integer/)