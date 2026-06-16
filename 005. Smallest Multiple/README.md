# Problem 5: Smallest Multiple

## 題目

2520 is the smallest number that can be divided by each of the numbers from 1 to 10 without any remainder.

What is the smallest positive number that is evenly divisible by all of the numbers from 1 to 20?

## 解題思路

求 1 到 20 所有數的最小公倍數（LCM）。

利用公式：

$$\text{lcm}(a, b) = \frac{a \times b}{\gcd(a, b)}$$

依序對 2, 3, ..., 20 累積計算 LCM 即可。

時間複雜度：$O(n \log m)$，其中 $n = 20$，$m$ 為中間結果的大小。

## 答案

```
232792560
```
