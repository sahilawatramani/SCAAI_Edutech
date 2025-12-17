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

[Open In App](https://geeksforgeeksapp.page.link/?link=https://www.geeksforgeeks.org/the-knights-tour-problem/?type%3Darticle%26id%3D12916&apn=free.programming.programming&isi=1641848816&ibi=org.geeksforgeeks.GeeksforGeeksDev&efr=1)

# The Knight's tour problem

Last Updated : 06 May, 2025

Comments

Improve

Suggest changes

266 Likes

Like

Report

Given an **n × n chessboard** with a **Knight** starting at the **top-left corner** (position (0, 0)). The task is to determine a valid Knight's Tour where where the Knight visits each cell **exactly once** following the standard **L-shaped** moves of a Knight in chess.

If a valid tour exists, print an **n × n grid** where each cell contains the step number (starting from 0) at which the Knight visits that cell. If no tour is possible, print **-1**.

**Examples:**

> **Input:** n = 5
>
> **Output:**
>
> 0 5 14 9 20
>
> 13 8 19 4 15
>
> 18 1 6 21 10
>
> 7 12 23 16 3
>
> 24 17 2 11 22
>
> **Explanation:** The output represents one valid Knight's Tour on a 5x5 board. The number in each cell indicates the order in which it is visited starting from (0, 0) as step 0.
>
> **Input:** n = 3
>
> **Output:** -1
>
> **Explanation:** It is not possible to find a valid Knight's Tour on a 3x3 chessboard since the Knight cannot visit all 9 cells exactly once without revisiting or getting stuck.

[Try it on GfG Practice \\
\\
![redirect icon](https://media.geeksforgeeks.org/auth-dashboard-uploads/Group-arrow.svg)](https://www.geeksforgeeks.org/problems/knight-walk4521/1)

### \[Naive Approach\] - Generate All Tours - O((n^2)\* (8^(n^2))) Time and O(n^2) Space

> The idea is to generate all possible tours one by one and check whether each tour satisfies the given constraints.
>
> while there are untried tours
>
> {
>
> generate the next tour
>
> if this tour covers all squares
>
> {
>
> print this path;
>
> }
>
> }

### Using Recursion + Backtracking - O(8^(n^2)) Time and O(n^2) Space

> The **idea** is to solve the **Knight's Tour** problem using **recursion** and **backtracking**. The recursive function explores all possible **knight moves** and backtracks if a move leads to an invalid position.
>
> We start from an empty solution vector and one by one add a Knight’s move). When we add a move, we check if adding the current move violates the problem constraint, if it does then we remove it and try other alternatives. If none of the alternatives works out then we go to the previous stage and remove the move added in the previous stage. If we reach the initial stage back then we say that no solution exists. If adding a move doesn’t violate constraints then we recursively add moves one by one. If the solution vector becomes complete then we print the solution.

**Step by Step Implementation:**

- Initialize a 2D board of size **n x n** filled with **-1** to track the knight's moves.
- Define two arrays **dx** and **dy** representing the **8** possible knight moves in x and y directions.
- Start from position **(0, 0)** and set it to **0** to indicate the knight's first move.
- Create a recursive function that tries all **valid** knight moves from the current cell using the **isSafe** function.
- If a move leads to a solution, return true, otherwise **backtrack** by resetting the cell to **-1**.
- The base case is when **step == n \* n**, meaning the entire board has been successfully visited.
- If the recursive function completes successfully, print the **filled board**, else return **-1** to indicate failure.

Loading Playground...

C++`
`

```
// C++ Code for Knights Tour Problem
```

```
// Using Recursion + Backtracking
```

```
#include <bits/stdc++.h>
```

```
using namespace std;
```

```
​
```

```
// Utility function to check if the
```

```
// move is valid
```

```
bool isSafe(int x, int y, int n,
```

```
             vector<vector<int>> &board) {
```

```

```

```
    return (x >= 0 && y >= 0 && x < n
```

```
             && y < n && board[x][y] == -1);
```

```
}
```

```
​
```

```
// Recursive function to solve Knight's Tour
```

```
bool knightTourUtil(int x, int y, int step, int n,
```

```
           vector<vector<int>> &board,
```

```
           vector<int> &dx, vector<int> &dy) {
```

```

```

```
    // If all squares are visited
```

```
    if (step == n * n) {
```

```
        return true;
```

```
    }
```

```
​
```

```
    // Try all 8 possible knight moves
```

```
    for (int i = 0; i < 8; i++) {
```

```
        int nx = x + dx[i];
```

```
        int ny = y + dy[i];
```

```
​
```

```
        if (isSafe(nx, ny, n, board)) {
```

```
            board[nx][ny] = step;
```

```
​
```

```
            if (knightTourUtil(nx, ny, step + 1,
```

```
                                n, board, dx, dy)) {
```

```

```

```
                return true;
```

```
            }
```

```
​
```

```
            // Backtrack
```

```
            board[nx][ny] = -1;
```

```
        }
```

```
    }
```

```
​
```

```
    return false;
```

```
}
```

```
​
```

```
// Function to start Knight's Tour
```

```
vector<vector<int>> knightTour(int n) {
```

```

```

```
    vector<vector<int>> board(n, vector<int>(n, -1));
```

```
​
```

```
    // 8 directions of knight moves
```

```
    vector<int> dx = {2, 1, -1, -2, -2, -1, 1, 2};
```

```
    vector<int> dy = {1, 2, 2, 1, -1, -2, -2, -1};
```

```
​
```

```
    // Start from top-left corner
```

```
    board[0][0] = 0;
```

```
​
```

```
    if (knightTourUtil(0, 0, 1, n, board, dx, dy)) {
```

```
        return board;
```

```
    }
```

```
​
```

```
    return { {-1} };
```

```
}
```

```
​
```

```
​
```

```
// Driver Code
```

```
int main() {
```

```
    int n = 5;
```

```
​
```

```
    vector<vector<int>> res = knightTour(n);
```

```
​
```

```
    for (auto &row : res) {
```

```
        for (int val : row) {
```

```
            cout << val << " ";
```

```
        }
```

```
        cout << endl;
```

```
    }
```

```
    return 0;
```

```
}
```

JavaPythonC#JavaScript

**Output**

```
0 5 14 9 20
13 8 19 4 15
18 1 6 21 10
7 12 23 16 3
24 17 2 11 22

```

**Time Complexity: O(8^(n^2)),** in the worst case due to 8 recursive moves from each of the n^2 cells.

**Auxiliary Space: O(n^2),** due to board and recursion stack.

### Using Warnsdorff's Algorithm - O(n^3) Time and O(n^2) Space

> When solving the Knight's Tour problem, backtracking isn't always the most efficient approach. Although it can find a solution, it may explore many wrong paths, leading to a slower solution. For example, if the correct move is the 8th choice, backtracking would try the first 7 incorrect moves before finding the right one.
>
> A better approach is **Warnsdorff's Algorithm**, which uses a heuristic to improve performance. The idea behind this algorithm is that, instead of trying all possible moves randomly, we prioritize the moves. In this scenario, we know that the next step is more likely to be in the south or east direction, so prioritizing paths that lead there first is a better strategy.

**Illustration**

![ezg3](https://media.geeksforgeeks.org/wp-content/uploads/20250502173112035925/ezg3.gif)

Loading Playground...

C++`
`

```
// C++ Code for Knight's Tour Problem
```

```
// Using Warnsdorff's Heuristic + Recursion + Backtracking
```

```
#include <bits/stdc++.h>
```

```
using namespace std;
```

```
​
```

```
// Count the number of onward moves from position (x, y)
```

```
int countOptions(const vector<vector<int>>& board, int x, int y,
```

```
                 const vector<pair<int, int>>& dir) {
```

```
    int count = 0;
```

```
    int n = board.size();
```

```
​
```

```
    for (int i = 0; i < 8; ++i) {
```

```
        int nx = x + dir[i].first;
```

```
        int ny = y + dir[i].second;
```

```
        if (nx >= 0 && ny >= 0 && nx < n && ny < n && board[nx][ny] == -1) {
```

```
            ++count;
```

```
        }
```

```
    }
```

```
    return count;
```

```
}
```

```
​
```

```
// Generate valid knight moves from (x, y), sorted by fewest onward moves
```

```
vector<pair<int, int>> getSortedMoves(const vector<vector<int>>& board,
```

```
                                      int x, int y,const vector<pair<int,
```

```
                                      int>>& dir) {
```

```

```

```
    // {optionsCount, directionIndex}
```

```
    vector<pair<int, int>> moveList;
```

```
​
```

```
    for (int i = 0; i < 8; ++i) {
```

```
        int nx = x + dir[i].first;
```

```
        int ny = y + dir[i].second;
```

```
​
```

```
        if (nx >= 0 && ny >= 0 && nx < board.size() && ny < board.size() &&
```

```
            board[nx][ny] == -1) {
```

```
            int options = countOptions(board, nx, ny, dir);
```

```
            moveList.emplace_back(options, i);
```

```
        }
```

```
    }
```

```

```

```
    // Warnsdorff's Rule
```

```
    sort(moveList.begin(), moveList.end());
```

```
    return moveList;
```

```
}
```

```
​
```

```
// Recursive function to solve the Knight's Tour
```

```
bool knightTourUtil(int x, int y, int step, int n,
```

```
                     vector<vector<int>>& board,
```

```
                     const vector<pair<int, int>>& dir) {
```

```

```

```

```

```
    if (step == n * n) return true;
```

```
​
```

```
    auto moves = getSortedMoves(board, x, y, dir);
```

```
​
```

```
    for (const auto& move : moves) {
```

```
        int dirIdx = move.second;
```

```
        int nx = x + dir[dirIdx].first;
```

```
        int ny = y + dir[dirIdx].second;
```

```
​
```

```
        board[nx][ny] = step;
```

```
        if (knightTourUtil(nx, ny, step + 1, n, board, dir))
```

```
            return true;
```

```
​
```

```
        // Backtrack
```

```
        board[nx][ny] = -1;
```

```
    }
```

```
​
```

```
    return false;
```

```
}
```

```
​
```

```
// Function to start Knight's Tour
```

```
vector<vector<int>> knightTour(int n) {
```

```
    vector<vector<int>> board(n, vector<int>(n, -1));
```

```
​
```

```
    // Define 8 knight moves (dx, dy)
```

```
    vector<pair<int, int>> dir = {
```

```
        {2, 1}, {1, 2}, {-1, 2}, {-2, 1},
```

```
        {-2, -1}, {-1, -2}, {1, -2}, {2, -1}
```

```
    };
```

```
​
```

```
    // Start from top-left corner
```

```
    board[0][0] = 0;
```

```
​
```

```
    if (knightTourUtil(0, 0, 1, n, board, dir)) {
```

```
        return board;
```

```
    }
```

```
​
```

```
    return {{-1}};
```

```
}
```

```
​
```

```
// Driver Code
```

```
int main() {
```

```
    int n = 5;
```

```
    vector<vector<int>> result = knightTour(n);
```

```
​
```

```
    for (const auto& row : result) {
```

```
        for (int val : row) {
```

```
            cout << val << " ";
```

```
        }
```

```
        cout << endl;
```

```
    }
```

```
​
```

```
    return 0;
```

```
}
```

JavaPythonC#JavaScript

**Output**

```
0 21 10 15 6
11 16 7 20 9
24 1 22 5 14
17 12 3 8 19
2 23 18 13 4

```

**Time Complexity:** O(n^3), in practice due to the greedy heuristic, though no strict worst-case bound since it's probabilistic.

**Space Complexity:** O(n^2), due to the storage required for the board.

Comment


More info

[K](https://www.geeksforgeeks.org/user/kartik/)

[kartik](https://www.geeksforgeeks.org/user/kartik/)

Follow

266

Improve

Article Tags :

- [Backtracking](https://www.geeksforgeeks.org/category/dsa/algorithm/backtracking/)
- [Mathematical](https://www.geeksforgeeks.org/category/dsa/algorithm/mathematical/)
- [DSA](https://www.geeksforgeeks.org/category/dsa/)
- [Amazon](https://www.geeksforgeeks.org/tag/amazon/)
- [chessboard-problems](https://www.geeksforgeeks.org/tag/chessboard-problems/)

+1 More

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

Like266

![Lightbox](https://www.geeksforgeeks.org/dsa/the-knights-tour-problem/)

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

Login Modal \| GeeksforGeeks

# Log in

New user ?Register Now

Continue with Google

or

Username or Email


Password

Remember me

Forgot Password

reCAPTCHA

Recaptcha requires verification.

I'm not a robot

reCAPTCHA

[Privacy](https://www.google.com/intl/en/policies/privacy/) \- [Terms](https://www.google.com/intl/en/policies/terms/)

Sign In

By creating this account, you agree to our [Privacy Policy](https://www.geeksforgeeks.org/privacy-policy/) & [Cookie Policy.](https://www.geeksforgeeks.org/legal/privacy-policy/#:~:text=the%20appropriate%20measures.-,COOKIE%20POLICY,-A%20cookie%20is)

# Create Account

Already have an account ?Log in

Continue with Google

or

Username or Email

Password

Institution / Organization

```

```

Sign Up

\*Please enter your email address or userHandle.

Back to Login

Reset Password

reCAPTCHA

Recaptcha requires verification.

[Privacy](https://www.google.com/intl/en/policies/privacy/) \- [Terms](https://www.google.com/intl/en/policies/terms/)

protected by **reCAPTCHA**

[Privacy](https://www.google.com/intl/en/policies/privacy/) \- [Terms](https://www.google.com/intl/en/policies/terms/)