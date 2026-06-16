# Problem 4: Largest Palindrome Product

## 題目

A palindromic number reads the same both ways. The largest palindrome made from the product of two 2-digit numbers is 9009 = 91 × 99.

Find the largest palindrome made from the product of two 3-digit numbers.

## 解題思路

暴力搜尋所有兩個三位數的乘積，檢查是否為回文數，並記錄最大值。

### 優化

1. 從大到小遍歷（999 往下），這樣更早找到大的回文數。
2. 內層迴圈只需從 `i` 開始往下（避免重複計算）。
3. 若當前乘積已小於目前最大回文數，可提前跳出內層迴圈。

時間複雜度：最壞 $O(n^2)$，其中 $n = 900$，但剪枝後實際遠小於此。

## 答案

```
906609
```
