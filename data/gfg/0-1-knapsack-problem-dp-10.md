- [DSA Tutorial](https://www.geeksforgeeks.org/dsa/dsa-tutorial-learn-data-structures-and-algorithms/)
- [Array](https://www.geeksforgeeks.org/dsa/introduction-to-arrays-data-structure-and-algorithm-tutorials/)
- [Strings](https://www.geeksforgeeks.org/dsa/string-data-structure/)
- [Linked List](https://www.geeksforgeeks.org/dsa/linked-list-data-structure/)
- [Stack](https://www.geeksforgeeks.org/dsa/stack-data-structure/)
- [Queue](https://www.geeksforgeeks.org/dsa/queue-data-structure/)
- [Tree](https://www.geeksforgeeks.org/dsa/introduction-to-tree-data-structure/)
- [Graph](https://www.geeksforgeeks.org/dsa/graph-data-structure-and-algorithms/)
- [Searching](https://www.geeksforgeeks.org/dsa/searching-algorithms/)
- [Sorting](https://www.geeksforgeeks.org/dsa/sorting-algorithms/)
- [Recursion](https://www.geeksforgeeks.org/introduction-to-recursion-2/)
- [Dynamic Programming](https://www.geeksforgeeks.org/competitive-programming/dynamic-programming/)
- [Binary Tree](https://www.geeksforgeeks.org/dsa/binary-tree-data-structure/)
- [Binary Search Tree](https://www.geeksforgeeks.org/dsa/binary-search-tree-data-structure/)
- [Heap](https://www.geeksforgeeks.org/dsa/heap-data-structure/)
- [Hashing](https://www.geeksforgeeks.org/dsa/hashing-data-structure/)

Sign In

▲

[Open In App](https://geeksforgeeksapp.page.link/?link=https://www.geeksforgeeks.org/0-1-knapsack-problem-dp-10/?type%3Darticle%26id%3D18430&apn=free.programming.programming&isi=1641848816&ibi=org.geeksforgeeks.GeeksforGeeksDev&efr=1)

# 0/1 Knapsack Problem

Last Updated : 23 Jul, 2025

Comments

Improve

Suggest changes

Like Article

Like

Report

Given **n** items where each item has some weight and profit associated with it and also given a bag with capacity **W**, \[i.e., the bag can hold at most **W** weight in it\]. The task is to put the items into the bag such that the sum of profits associated with them is the maximum possible.

**Note:** The constraint here is we can either put an item completely into the bag or cannot put it at all \[It is not possible to put a part of an item into the bag\].

> **Input:** W = 4, profit\[\] = \[1, 2, 3\], weight\[\] = \[4, 5, 1\]
>
> **Output:** 3
>
> **Explanation:** There are two items which have weight less than or equal to 4. If we select the item with weight 4, the possible profit is 1. And if we select the item with weight 1, the possible profit is 3. So the maximum possible profit is 3. Note that we cannot put both the items with weight 4 and 1 together as the capacity of the bag is 4.
>
> **Input:** W = 3, profit\[\] = \[1, 2, 3\], weight\[\] = \[4, 5, 6\]
>
> **Output:** 0

[Try it on GfG Practice \\
\\
![redirect icon](https://media.geeksforgeeks.org/auth-dashboard-uploads/Group-arrow.svg)](https://www.geeksforgeeks.org/problems/0-1-knapsack-problem0945/1)

Table of Content

- [\[Naive Approach\] Using Recursion O(2^n) Time and O(n) Space](https://www.geeksforgeeks.org/dsa/0-1-knapsack-problem-dp-10/#recursion-approach-o2n-time-and-on-space)
- [\[Better Approach 1\] Using Top-Down DP (Memoization)- O(n x W) Time and Space](https://www.geeksforgeeks.org/dsa/0-1-knapsack-problem-dp-10/#memoization-approach-on-x-w-time-and-space)
- [\[Better Approach 2\] Using Bottom-Up DP (Tabulation) - O(n x W) Time and Space](https://www.geeksforgeeks.org/dsa/0-1-knapsack-problem-dp-10/#tabulation-or-bottomup-approach-on-x-w-time-and-space)
- [\[Expected Approach\] Using Bottom-Up DP (Space-Optimized) - O(n x W) Time and O(W) Space](https://www.geeksforgeeks.org/dsa/0-1-knapsack-problem-dp-10/#space-optimized-approach-on-x-w-time-and-ow-space)
- [Problems based on 0-1 Knapsack](https://www.geeksforgeeks.org/dsa/0-1-knapsack-problem-dp-10/#problems-based-on-01-knapsack)

### **\[Naive Approach\] Using Recursion** O(2^n) Time and O(n) Space

> A simple solution is to consider all subsets of items and calculate the total weight and value of all subsets. Consider the only subsets whose total weight is smaller than W. From all such subsets, pick the subset with maximum value.
>
> _**Optimal Substructure**_ **:** To consider all subsets of items, there can be two cases for every item.
>
> - **Case 1:** The item is included in the optimal subset.
> - **Case 2:** The item is not included in the optimal set.

Follow the below steps to solve the problem:

The maximum value obtained from 'n' items is the max of the following two values.

- Case 1 (pick the nth item): Value of the nth item + maximum value obtained by remaining (n-1) items and remaining weight i.e. (W-weight of the nth item).
- Case 2 (don't pick the nth item): Maximum value obtained by (n-1) items and W weight.
- If the weight of the 'nth' item is greater than 'W', then the nth item cannot be included and **Case 2** is the only possibility.

C++`
#include <bits/stdc++.h>
using namespace std;
// Returns the maximum value that
// can be put in a knapsack of capacity W
int knapsackRec(int W, vector<int> &val, vector<int> &wt, int n) {
    // Base Case
    if (n == 0 || W == 0)
        return 0;
    int pick = 0;
    // Pick nth item if it does not exceed the capacity of knapsack
    if (wt[n - 1] <= W)
        pick = val[n - 1] + knapsackRec(W - wt[n - 1], val, wt, n - 1);

    // Don't pick the nth item
    int notPick = knapsackRec(W, val, wt, n - 1);

    return max(pick, notPick);
}
int knapsack(int W, vector<int> &val, vector<int> &wt) {
    int n = val.size();
    return knapsackRec(W, val, wt, n);
}
int main() {
    vector<int> val = {1, 2, 3};
    vector<int> wt = {4, 5, 1};
    int W = 4;
    cout << knapsack(W, val, wt) << endl;
    return 0;
}
`Java`
import java.util.*;
class GfG {
    // Returns the maximum value that
    // can be put in a knapsack of capacity W
    static int knapsackRec(int W, int[] val, int[] wt, int n) {
        // Base Case
        if (n == 0 || W == 0)
            return 0;
        int pick = 0;
        // Pick nth item if it does not exceed the capacity of knapsack
        if (wt[n - 1] <= W)
            pick = val[n - 1] + knapsackRec(W - wt[n - 1], val, wt, n - 1);

        // Don't pick the nth item
        int notPick = knapsackRec(W, val, wt, n - 1);

        return Math.max(pick, notPick);
    }
    static int knapsack(int W, int[] val, int[] wt) {
        int n = val.length;
        return knapsackRec(W, val, wt, n);
    }
    public static void main(String[] args) {
        int[] val = {1, 2, 3};
        int[] wt = {4, 5, 1};
        int W = 4;
        System.out.println(knapsack(W, val, wt));
    }
}
`Python`
# Returns the maximum value that
# can be put in a knapsack of capacity W
def knapsackRec(W, val, wt, n):
    # Base Case
    if n == 0 or W == 0:
        return 0
    pick = 0
    # Pick nth item if it does not exceed the capacity of knapsack
    if wt[n - 1] <= W:
        pick = val[n - 1] + knapsackRec(W - wt[n - 1], val, wt, n - 1)

    # Don't pick the nth item
    notPick = knapsackRec(W, val, wt, n - 1)

    return max(pick, notPick)
def knapsack(W, val, wt):
    n = len(val)
    return knapsackRec(W, val, wt, n)
if __name__ == "__main__":
    val = [1, 2, 3]
    wt = [4, 5, 1]
    W = 4
    print(knapsack(W, val, wt))
`C#`
using System;
class GfG {
    // Returns the maximum value that
    // can be put in a knapsack of capacity W
    static int knapsackRec(int W, int[] val, int[] wt, int n) {
        // Base Case
        if (n == 0 || W == 0)
            return 0;
        int pick = 0;
        // Pick nth item if it does not exceed the capacity of knapsack
        if (wt[n - 1] <= W)
            pick = val[n - 1] + knapsackRec(W - wt[n - 1], val, wt, n - 1);

        // Don't pick the nth item
        int notPick = knapsackRec(W, val, wt, n - 1);

        return Math.Max(pick, notPick);
    }
    static int knapsack(int W, int[] val, int[] wt) {
        int n = val.Length;
        return knapsackRec(W, val, wt, n);
    }
    static void Main() {
        int[] val = { 1, 2, 3 };
        int[] wt = { 4, 5, 1 };
        int W = 4;
        Console.WriteLine(knapsack(W, val, wt));
    }
}
`JavaScript`
// Returns the maximum value that
// can be put in a knapsack of capacity W
function knapsackRec(W, val, wt, n) {
    // Base Case
    if (n === 0 || W === 0)
        return 0;
    let pick = 0;
    // Pick nth item if it does not exceed the capacity of knapsack
    if (wt[n - 1] <= W)
        pick = val[n - 1] + knapsackRec(W - wt[n - 1], val, wt, n - 1);

    // Don't pick the nth item
    let notPick = knapsackRec(W, val, wt, n - 1);

    return Math.max(pick, notPick);
}
function knapsack(W, val, wt) {
    let n = val.length;
    return knapsackRec(W, val, wt, n);
}
// Driver Code
let val = [1, 2, 3];
let wt = [4, 5, 1];
let W = 4;
console.log(knapsack(W, val, wt));
`

**Output**

```
3

```

Below is an example run of the above implementation.

![Recursion-Tree-for-01-KnapSack-2](https://media.geeksforgeeks.org/wp-content/uploads/20250312122618748210/Recursion-Tree-for-01-KnapSack-2.webp)

### \[Better Approach 1\] Using Top-Down DP (Memoization)- O(n x W) Time and Space

**Note:** The above function using recursion computes the same subproblems again and again. See the following recursion tree, K(1, 1) is being evaluated twice.

![Recursion-tree-for-01-Knapsack-3-1](https://media.geeksforgeeks.org/wp-content/uploads/20250312122610325590/Recursion-tree-for-01-Knapsack-3-1.webp)

As there are repetitions of the same subproblem again and again we can implement the following idea to solve the problem.

> If we get a subproblem the first time, we can solve this problem by creating a 2-D array that can store a particular state (n, w). Now if we come across the same state (n, w) again instead of calculating it i again we can directly return its result stored in the table in constant time.

C++`
#include <bits/stdc++.h>
using namespace std;
// Returns the maximum value that
// can be put in a knapsack of capacity W
int knapsackRec(int W, vector<int> &val, vector<int> &wt, int n,
                                        vector<vector<int>> &memo) {
    // Base Case
    if (n == 0 || W == 0)
        return 0;
    // Check if we have previously calculated the same subproblem
    if(memo[n][W] != -1)
        return memo[n][W];
    int pick = 0;
    // Pick nth item if it does not exceed the capacity of knapsack
    if (wt[n - 1] <= W)
        pick = val[n - 1] + knapsackRec(W - wt[n - 1], val, wt, n - 1, memo);

    // Don't pick the nth item
    int notPick = knapsackRec(W, val, wt, n - 1, memo);

    // Store the result in memo[n][W] and return it
    return memo[n][W] = max(pick, notPick);
}
int knapsack(int W, vector<int> &val, vector<int> &wt) {
    int n = val.size();

    // Memoization table to store the results
    vector<vector<int>> memo(n + 1, vector<int>(W + 1, -1));

    return knapsackRec(W, val, wt, n, memo);
}
int main() {
    vector<int> val = {1, 2, 3};
    vector<int> wt = {4, 5, 1};
    int W = 4;
    cout << knapsack(W, val, wt) << endl;
    return 0;
}
`Java`
import java.util.*;
class GfG {
    // Returns the maximum value that
    // can be put in a knapsack of capacity W
    static int knapsackRec(int W, int[] val, int[] wt, int n, int[][] memo) {
        // Base Case
        if (n == 0 || W == 0)
            return 0;
        // Check if we have previously calculated the same subproblem
        if (memo[n][W] != -1)
            return memo[n][W];
        int pick = 0;
        // Pick nth item if it does not exceed the capacity of knapsack
        if (wt[n - 1] <= W)
            pick = val[n - 1] + knapsackRec(W - wt[n - 1], val, wt, n - 1, memo);
        // Don't pick the nth item
        int notPick = knapsackRec(W, val, wt, n - 1, memo);
        // Store the result in memo[n][W] and return it
        return memo[n][W] = Math.max(pick, notPick);
    }
    static int knapsack(int W, int[] val, int[] wt) {
        int n = val.length;
        // Memoization table to store the results
        int[][] memo = new int[n + 1][W + 1];
        // Initialize memoization table with -1
        for (int i = 0; i <= n; i++) {
            for (int j = 0; j <= W; j++)
                memo[i][j] = -1;
        }
        return knapsackRec(W, val, wt, n, memo);
    }
    public static void main(String[] args) {
        int[] val = { 1, 2, 3 };
        int[] wt = { 4, 5, 1 };
        int W = 4;
        System.out.println(knapsack(W, val, wt));
    }
}
`Python`
# Returns the maximum value that
# can be put in a knapsack of capacity W
def knapsackRec(W, val, wt, n, memo):
    # Base Case
    if n == 0 or W == 0:
        return 0
    # Check if we have previously calculated the same subproblem
    if memo[n][W] != -1:
        return memo[n][W]
    pick = 0
    # Pick nth item if it does not exceed the capacity of knapsack
    if wt[n - 1] <= W:
        pick = val[n - 1] + knapsackRec(W - wt[n - 1], val, wt, n - 1, memo)
    # Don't pick the nth item
    notPick = knapsackRec(W, val, wt, n - 1, memo)
    # Store the result in memo[n][W] and return it
    memo[n][W] = max(pick, notPick)
    return memo[n][W]
def knapsack(W, val, wt):
    n = len(val)
    # Memoization table to store the results
    memo = [[-1] * (W + 1) for _ in range(n + 1)]
    return knapsackRec(W, val, wt, n, memo)
if __name__ == "__main__":
    val = [1, 2, 3]
    wt = [4, 5, 1]
    W = 4
    print(knapsack(W, val, wt))
`C#`
using System;
class GfG {
    // Returns the maximum value that
    // can be put in a knapsack of capacity W
    static int KnapsackRec(int W, int[] val, int[] wt, int n, ref int[,] memo) {

        // Base Case
        if (n == 0 || W == 0)
            return 0;
        // Check if we have previously calculated the same subproblem
        if (memo[n, W] != -1)
            return memo[n, W];
        int pick = 0;
        // Pick nth item if it does not exceed the capacity of knapsack
        if (wt[n - 1] <= W)
            pick = val[n - 1] + KnapsackRec(W - wt[n - 1], val, wt, n - 1, ref memo);
        // Don't pick the nth item
        int notPick = KnapsackRec(W, val, wt, n - 1, ref memo);
        // Store the result in memo[n, W] and return it
        return memo[n, W] = Math.Max(pick, notPick);
    }
    static int Knapsack(int W, int[] val, int[] wt) {
        int n = val.Length;
        // Memoization table to store the results
        int[,] memo = new int[n + 1, W + 1];
        // Initialize memo table with -1
        for (int i = 0; i <= n; i++)
        {
            for (int j = 0; j <= W; j++)
            {
                memo[i, j] = -1;
            }
        }
        return KnapsackRec(W, val, wt, n, ref memo);
    }
    static void Main() {
        int[] val = { 1, 2, 3 };
        int[] wt = { 4, 5, 1 };
        int W = 4;
        Console.WriteLine(Knapsack(W, val, wt));
    }
}
`JavaScript`
// Returns the maximum value that
// can be put in a knapsack of capacity W
function knapsackRec(W, val, wt, n, memo) {
    // Base Case
    if (n === 0 || W === 0)
        return 0;
    // Check if we have previously calculated the same subproblem
    if (memo[n][W] !== -1)
        return memo[n][W];
    let pick = 0;
    // Pick nth item if it does not exceed the capacity of knapsack
    if (wt[n - 1] <= W)
        pick = val[n - 1] + knapsackRec(W - wt[n - 1], val, wt, n - 1, memo);
    // Don't pick the nth item
    let notPick = knapsackRec(W, val, wt, n - 1, memo);
    // Store the result in memo[n][W] and return it
    memo[n][W] = Math.max(pick, notPick);
    return memo[n][W];
}
function knapsack(W, val, wt) {
    const n = val.length;
    // Memoization table to store the results
    const memo = Array.from({ length: n + 1 }, () => Array(W + 1).fill(-1));
    return knapsackRec(W, val, wt, n, memo);
}
// Driver Code
const val = [1, 2, 3];
const wt = [4, 5, 1];
const W = 4;
console.log(knapsack(W, val, wt));
`

**Output**

```
3

```

### \[Better Approach 2\] Using Bottom-Up DP (Tabulation) - O(n x W) Time and Space

There are two parameters that change in the recursive solution and these parameters go from 0 to n and 0 to W. So we create a 2D dp\[\]\[\] array of size (n+1) x (W+1), such that **dp\[i\]\[j\]** stores the maximum value we can get using **i** items such that the knapsack capacity is **j**.

- We first fill the known entries when m is 0 or n is 0.
- Then we fill the remaining entries using the recursive formula.

For each item i and knapsack capacity j, we decide whether to pick the item or not.

- **If we don't pick the item:** dp\[i\]\[j\] remains same as the previous item, that is dp\[i - 1\]\[j\].
- **If we pick the item:** dp\[i\]\[j\] is updated to val\[i\] + dp\[i - 1\]\[j - wt\[i\]\] **.**

C++`
#include <bits/stdc++.h>
using namespace std;
// Returns the maximum value that
// can be put in a knapsack of capacity W
int knapsack(int W, vector<int> &val, vector<int> &wt) {
    int n = wt.size();
    vector<vector<int>> dp(n + 1, vector<int>(W + 1));
    // Build table dp[][] in bottom-up manner
    for (int i = 0; i <= n; i++) {
        for (int j = 0; j <= W; j++) {

            // If there is no item or the knapsack's capacity is 0
            if (i == 0 || j == 0)
                dp[i][j] = 0;
            else {
                int pick = 0;

                // Pick ith item if it does not exceed the capacity of knapsack
                if(wt[i - 1] <= j)
                    pick = val[i - 1] + dp[i - 1][j - wt[i - 1]];

                // Don't pick the ith item
                int notPick = dp[i - 1][j];

                dp[i][j] = max(pick, notPick);
            }
        }
    }
    return dp[n][W];
}
int main() {
    vector<int> val = {1, 2, 3};
    vector<int> wt = {4, 5, 1};
    int W = 4;
    cout << knapsack(W, val, wt) << endl;
    return 0;
}
`Java`
import java.util.*;
class GfG {
    // Returns the maximum value that
    // can be put in a knapsack of capacity W
    static int knapsack(int W, int[] val, int[] wt) {
        int n = wt.length;
        int[][] dp = new int[n + 1][W + 1];
        // Build table dp[][] in bottom-up manner
        for (int i = 0; i <= n; i++) {
            for (int j = 0; j <= W; j++) {
                // If there is no item or the knapsack's capacity is 0
                if (i == 0 || j == 0)
                    dp[i][j] = 0;
                else {
                    int pick = 0;
                    // Pick ith item if it does not exceed the capacity of knapsack
                    if (wt[i - 1] <= j)
                        pick = val[i - 1] + dp[i - 1][j - wt[i - 1]];
                    // Don't pick the ith item
                    int notPick = dp[i - 1][j];
                    dp[i][j] = Math.max(pick, notPick);
                }
            }
        }
        return dp[n][W];
    }
    public static void main(String[] args) {
        int[] val = {1, 2, 3};
        int[] wt = {4, 5, 1};
        int W = 4;
        System.out.println(knapsack(W, val, wt));
    }
}
`Python`
def knapsack(W, val, wt):
    n = len(wt)
    dp = [[0 for _ in range(W + 1)] for _ in range(n + 1)]
    # Build table dp[][] in bottom-up manner
    for i in range(n + 1):
        for j in range(W + 1):
            # If there is no item or the knapsack's capacity is 0
            if i == 0 or j == 0:
                dp[i][j] = 0
            else:
                pick = 0
                # Pick ith item if it does not exceed the capacity of knapsack
                if wt[i - 1] <= j:
                    pick = val[i - 1] + dp[i - 1][j - wt[i - 1]]
                # Don't pick the ith item
                notPick = dp[i - 1][j]
                dp[i][j] = max(pick, notPick)
    return dp[n][W]
if __name__ == "__main__":
    val = [1, 2, 3]
    wt = [4, 5, 1]
    W = 4

    print(knapsack(W, val, wt))
`C#`
using System;
using System.Linq;
class GfG {
    // Returns the maximum value that
    // can be put in a knapsack of capacity W
    static int Knapsack(int W, int[] val, int[] wt) {
        int n = wt.Length;
        int[,] dp = new int[n + 1, W + 1];
        // Build table dp[][] in bottom-up manner
        for (int i = 0; i <= n; i++) {
            for (int j = 0; j <= W; j++) {

                // If there is no item or the knapsack's capacity is 0
                if (i == 0 || j == 0)
                    dp[i, j] = 0;
                else {
                    int pick = 0;
                    // Pick ith item if it does not exceed the capacity of knapsack
                    if (wt[i - 1] <= j)
                        pick = val[i - 1] + dp[i - 1, j - wt[i - 1]];
                    // Don't pick the ith item
                    int notPick = dp[i - 1, j];
                    dp[i, j] = Math.Max(pick, notPick);
                }
            }
        }
        return dp[n, W];
    }
    static void Main() {
        int[] val = { 1, 2, 3 };
        int[] wt = { 4, 5, 1 };
        int W = 4;
        Console.WriteLine(Knapsack(W, val, wt));
    }
}
`JavaScript`
// Returns the maximum value that
// can be put in a knapsack of capacity W
function knapsack(W, val, wt) {
    let n = wt.length;
    let dp = Array.from({ length: n + 1 }, () => Array(W + 1).fill(0));
    // Build table dp[][] in bottom-up manner
    for (let i = 0; i <= n; i++) {
        for (let j = 0; j <= W; j++) {
            // If there is no item or the knapsack's capacity is 0
            if (i === 0 || j === 0)
                dp[i][j] = 0;
            else {
                let pick = 0;
                // Pick ith item if it does not exceed the capacity of knapsack
                if (wt[i - 1] <= j)
                    pick = val[i - 1] + dp[i - 1][j - wt[i - 1]];
                // Don't pick the ith item
                let notPick = dp[i - 1][j];
                dp[i][j] = Math.max(pick, notPick);
            }
        }
    }
    return dp[n][W];
}
// Driver code
let val = [1, 2, 3];
let wt = [4, 5, 1];
let W = 4;
console.log(knapsack(W, val, wt));
`

**Output**

```
3

```

### \[Expected Approach\] Using Bottom-Up DP (Space-Optimized) **\- O(n x W) Time and O(W) Space**

> For calculating the current row of the dp\[\] array we require only previous row, but if we start traversing the rows from right to left then it can be done with a single row only

C++`
#include <bits/stdc++.h>
using namespace std;
// Function to find the maximum profit
int knapsack(int W, vector<int> &val, vector<int> &wt) {
    // Initializing dp vector
    vector<int> dp(W + 1, 0);
    // Taking first i elements
    for (int i = 1; i <= wt.size(); i++) {

        // Starting from back, so that we also have data of
        // previous computation of i-1 items
        for (int j = W; j >= wt[i - 1]; j--) {
            dp[j] = max(dp[j], dp[j - wt[i - 1]] + val[i - 1]);
        }
    }
    return dp[W];
}
int main() {
    vector<int> val = {1, 2, 3};
    vector<int> wt = {4, 5, 1};
    int W = 4;
    cout << knapsack(W, val, wt) << endl;
    return 0;
}
`Java`
import java.util.*;
class GfG {
    // Function to find the maximum profit
    static int knapsack(int W, int[] val, int[] wt) {

        // Initializing dp array
        int[] dp = new int[W + 1];

        // Taking first i elements
        for (int i = 1; i <= wt.length; i++) {

            // Starting from back, so that we also have data of
            // previous computation of i-1 items
            for (int j = W; j >= wt[i - 1]; j--) {
                dp[j] = Math.max(dp[j], dp[j - wt[i - 1]] + val[i - 1]);
            }
        }
        return dp[W];
    }
    public static void main(String[] args) {
        int[] val = {1, 2, 3};
        int[] wt = {4, 5, 1};
        int W = 4;
        System.out.println(knapsack(W, val, wt));
    }
}
`Python`
# Function to find the maximum profit
def knapsack(W, val, wt):

    # Initializing dp list
    dp = [0] * (W + 1)
    # Taking first i elements
    for i in range(1, len(wt) + 1):

        # Starting from back, so that we also have data of
        # previous computation of i-1 items
        for j in range(W, wt[i - 1] - 1, -1):
            dp[j] = max(dp[j], dp[j - wt[i - 1]] + val[i - 1])

    return dp[W]
if __name__ == "__main__":
    val = [1, 2, 3]
    wt = [4, 5, 1]
    W = 4
    print(knapsack(W, val, wt))
`C#`
using System;
class GfG {

    // Function to find the maximum profit
    static int Knapsack(int W, int[] val, int[] wt) {

        // Initializing dp array
        int[] dp = new int[W + 1];
        // Taking first i elements
        for (int i = 1; i <= wt.Length; i++) {

            // Starting from back, so that we also have data of
            // previous computation of i-1 items
            for (int j = W; j >= wt[i - 1]; j--) {
                dp[j] = Math.Max(dp[j], dp[j - wt[i - 1]] + val[i - 1]);
            }
        }
        return dp[W];
    }
    static void Main() {
        int[] val = { 1, 2, 3 };
        int[] wt = { 4, 5, 1 };
        int W = 4;
        Console.WriteLine(Knapsack(W, val, wt));
    }
}
`JavaScript`
// Function to find the maximum profit
function knapsack(W, val, wt) {
    // Initializing dp array
    let dp = new Array(W + 1).fill(0);
    // Taking first i elements
    for (let i = 1; i <= wt.length; i++) {

        // Starting from back, so that we also have data of
        // previous computation of i-1 items
        for (let j = W; j >= wt[i - 1]; j--) {
            dp[j] = Math.max(dp[j], dp[j - wt[i - 1]] + val[i - 1]);
        }
    }
    return dp[W];
}
// Driver Code
let val = [1, 2, 3];
let wt = [4, 5, 1];
let W = 4;
console.log(knapsack(W, val, wt));
`

**Output**

```
3

```

### Problems based on 0-1 Knapsack

- [Unbounded Knapsack](https://www.geeksforgeeks.org/dsa/unbounded-knapsack-repetition-items-allowed/)
- [Double Knapsack](https://www.geeksforgeeks.org/dsa/double-knapsack-dynamic-programming/)
- [Subset Sum](https://www.geeksforgeeks.org/dsa/coin-change-dp-7/)
- [Coin Change - Count Ways](https://www.geeksforgeeks.org/dsa/coin-change-dp-7/)
- [Coin Change - Min Coins](https://www.geeksforgeeks.org/dsa/find-minimum-number-of-coins-that-make-a-change/)
- [Partition Equal Subset Sum](https://www.geeksforgeeks.org/dsa/partition-problem-dp-18/)
- [Minimum Subset Sum Difference](https://www.geeksforgeeks.org/dsa/partition-a-set-into-two-subsets-such-that-the-difference-of-subset-sums-is-minimum/)
- [Maximum Segments](https://www.geeksforgeeks.org/dsa/maximum-number-segments-lengths-b-c/)

Instream Video Player

Knapsack Problem - Approach to write the code (Dynamic Programming)

Comment


More info

[K](https://www.geeksforgeeks.org/user/kartik/)

[kartik](https://www.geeksforgeeks.org/user/kartik/)

Follow

Improve

Article Tags :

- [Dynamic Programming](https://www.geeksforgeeks.org/category/dsa/algorithm/dynamic-programming/)
- [DSA](https://www.geeksforgeeks.org/category/dsa/)
- [Snapdeal](https://www.geeksforgeeks.org/tag/snapdeal/)
- [Zoho](https://www.geeksforgeeks.org/tag/zoho/)
- [MakeMyTrip](https://www.geeksforgeeks.org/tag/makemytrip/)
- [Visa](https://www.geeksforgeeks.org/tag/visa/)
- [knapsack](https://www.geeksforgeeks.org/tag/knapsack/)

+3 More

### Explore

## DSA Fundamentals

[Logic Building Problems\\
\\
2 min read](https://www.geeksforgeeks.org/dsa/logic-building-problems/) [Analysis of Algorithms\\
\\
1 min read](https://www.geeksforgeeks.org/dsa/analysis-of-algorithms/)

## Data Structures

[Array Data Structure\\
\\
3 min read](https://www.geeksforgeeks.org/dsa/array-data-structure-guide/) [String in Data Structure\\
\\
2 min read](https://www.geeksforgeeks.org/dsa/string-data-structure/) [Hashing in Data Structure\\
\\
2 min read](https://www.geeksforgeeks.org/dsa/hashing-data-structure/) [Linked List Data Structure\\
\\
2 min read](https://www.geeksforgeeks.org/dsa/linked-list-data-structure/) [Stack Data Structure\\
\\
2 min read](https://www.geeksforgeeks.org/dsa/stack-data-structure/) [Queue Data Structure\\
\\
2 min read](https://www.geeksforgeeks.org/dsa/queue-data-structure/) [Tree Data Structure\\
\\
2 min read](https://www.geeksforgeeks.org/dsa/tree-data-structure/) [Graph Data Structure\\
\\
3 min read](https://www.geeksforgeeks.org/dsa/graph-data-structure/) [Trie Data Structure\\
\\
15+ min read](https://www.geeksforgeeks.org/dsa/trie-insert-and-search/)

## Algorithms

[Searching Algorithms\\
\\
2 min read](https://www.geeksforgeeks.org/dsa/searching-algorithms/) [Sorting Algorithms\\
\\
3 min read](https://www.geeksforgeeks.org/dsa/sorting-algorithms/) [Introduction to Recursion\\
\\
14 min read](https://www.geeksforgeeks.org/introduction-to-recursion-2/) [Greedy Algorithms\\
\\
3 min read](https://www.geeksforgeeks.org/dsa/greedy-algorithms/) [Graph Algorithms\\
\\
3 min read](https://www.geeksforgeeks.org/dsa/graph-data-structure-and-algorithms/) [Dynamic Programming or DP\\
\\
3 min read](https://www.geeksforgeeks.org/competitive-programming/dynamic-programming/) [Bitwise Algorithms\\
\\
4 min read](https://www.geeksforgeeks.org/dsa/bitwise-algorithms/)

## Advanced

[Segment Tree\\
\\
2 min read](https://www.geeksforgeeks.org/dsa/segment-tree-data-structure/) [Binary Indexed Tree or Fenwick Tree\\
\\
15 min read](https://www.geeksforgeeks.org/dsa/binary-indexed-tree-or-fenwick-tree-2/) [Square Root (Sqrt) Decomposition Algorithm\\
\\
15+ min read](https://www.geeksforgeeks.org/dsa/square-root-sqrt-decomposition-algorithm/) [Binary Lifting\\
\\
15+ min read](https://www.geeksforgeeks.org/competitive-programming/binary-lifting-guide-for-competitive-programming/) [Geometry\\
\\
2 min read](https://www.geeksforgeeks.org/maths/geometry/)

## Interview Preparation

[Interview Corner\\
\\
3 min read](https://www.geeksforgeeks.org/interview-corner/) [GfG160\\
\\
3 min read](https://www.geeksforgeeks.org/blogs/gfg160-160-days-of-problem-solving/)

## Practice Problem

[GeeksforGeeks Practice - Leading Online Coding Platform\\
\\
6 min read](https://www.geeksforgeeks.org/blogs/geeksforgeeks-practice-best-online-coding-platform/) [Problem of The Day - Develop the Habit of Coding\\
\\
5 min read](https://www.geeksforgeeks.org/blogs/problem-of-the-day-develop-the-habit-of-coding/)

Like

![Lightbox](https://www.geeksforgeeks.org/dsa/0-1-knapsack-problem-dp-10/)

Improvement

Suggest changes

Suggest Changes

Help us improve. Share your suggestions to enhance the article. Contribute your expertise and make a difference in the GeeksforGeeks portal.

![geeksforgeeks-suggest-icon](https://media.geeksforgeeks.org/auth-dashboard-uploads/suggestChangeIcon.png)

Create Improvement

Enhance the article with your expertise. Contribute to the GeeksforGeeks community and help create better learning resources for all.

![geeksforgeeks-improvement-icon](https://media.geeksforgeeks.org/auth-dashboard-uploads/createImprovementIcon.png)

Suggest Changes

min 4 words, max Words Limit:1000

## Thank You!

Your suggestions are valuable to us.

## What kind of Experience do you want to share?

[Interview Experiences](https://write.geeksforgeeks.org/posts-new?cid=e8fc46fe-75e7-4a4b-be3c-0c862d655ed0) [Admission Experiences](https://write.geeksforgeeks.org/posts-new?cid=82536bdb-84e6-4661-87c3-e77c3ac04ede) [Career Journeys](https://write.geeksforgeeks.org/posts-new?cid=5219b0b2-7671-40a0-9bda-503e28a61c31) [Work Experiences](https://write.geeksforgeeks.org/posts-new?cid=22ae3354-15b6-4dd4-a5b4-5c7a105b8a8f) [Campus Experiences](https://write.geeksforgeeks.org/posts-new?cid=c5e1ac90-9490-440a-a5fa-6180c87ab8ae) [Competitive Exam Experiences](https://write.geeksforgeeks.org/posts-new?cid=5ebb8fe9-b980-4891-af07-f2d62a9735f2)