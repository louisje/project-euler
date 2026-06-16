# Problem 1: Multiples of 3 or 5

## 題目

If we list all the natural numbers below 10 that are multiples of 3 or 5, we get 3, 5, 6 and 9. The sum of these multiples is 23.

Find the sum of all the multiples of 3 or 5 below 1000.

## 解題思路

最直觀的方式是遍歷 1 到 999 的所有整數，檢查每個數是否能被 3 或 5 整除，若是則加入總和。

時間複雜度：$O(n)$，其中 $n = 999$。

### 進階解法（數學公式）

利用等差數列求和公式，可以在 $O(1)$ 時間內求解：

$$
S = S_3 + S_5 - S_{15}
$$

其中 $S_k$ 為所有小於 1000 且為 $k$ 的倍數之和：

$$
S_k = k \cdot \frac{m(m+1)}{2}, \quad m = \lfloor (999) / k \rfloor
$$

減去 $S_{15}$ 是為了避免同時被 3 和 5 整除的數被重複計算（排容原理）。

## 答案

```
233168
```
