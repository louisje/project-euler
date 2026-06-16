# Problem 3: Largest Prime Factor

## 題目

The prime factors of 13195 are 5, 7, 13 and 29.

What is the largest prime factor of the number 600851475143?

## 解題思路

使用試除法（Trial Division）：從最小的質因數 2 開始，不斷將 $n$ 除以當前因數直到無法整除，再嘗試下一個因數。當所有小因數都被除盡後，剩餘的 $n$ 即為最大質因數。

關鍵優化：只需嘗試到 $\sqrt{n}$，因為若 $n$ 有一個大於 $\sqrt{n}$ 的質因數，它最多只有一個，且就是最後剩下的 $n$。

時間複雜度：$O(\sqrt{n})$

## 答案

```
6857
```
