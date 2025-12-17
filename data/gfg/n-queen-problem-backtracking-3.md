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

[Open In App](https://geeksforgeeksapp.page.link/?link=https://www.geeksforgeeks.org/n-queen-problem-backtracking-3/?type%3Darticle%26id%3D13387&apn=free.programming.programming&isi=1641848816&ibi=org.geeksforgeeks.GeeksforGeeksDev&efr=1)

# N Queen Problem

Last Updated : 23 Jul, 2025

Comments

Improve

Suggest changes

261 Likes

Like

Report

Given an integer **n**, the task is to find the solution to the **n-queens problem**, where **n** queens are placed on an **n\*n** chessboard such that no two queens can attack each other.

The **N** Queen is the problem of placing **N** chess queens on an **N×N** chessboard so that no two queens attack each other.

![N-Queen-Problem](https://media.geeksforgeeks.org/wp-content/uploads/20230814111624/N-Queen-Problem-660.png)

For example, the following is a solution for the 4 Queen problem.

![Solution-Of-4-Queen-Problem](https://media.geeksforgeeks.org/wp-content/uploads/20230814111654/Solution-Of-4-Queen-Problem-300.png)

Examples:

> **Input:** 4
>
> **Output:**\[2, 4, 1, 3\]
>
> **Explanation:**\[2, 4, 1, 3 \] and \[3, 1, 4, 2\] are the two possible solutions.
>
> **Input:** 1
>
> **Output:**\[1\]
>
> **Explanation:** Only one queen can be placed in the single cell available.

### \[Naive Approach\] - Using Backtracking - O(n\*n!) Time and O(n\*n) Space

> The idea is to use [backtracking](https://www.geeksforgeeks.org/dsa/introduction-to-backtracking-2/) to check all possible combinations of n queens in a chessboard of order **n\*n**. To do so, first **create** an **auxiliary** matrix **mat\[\]\[\]** of order n\*n to **mark** the **cellsoccupied** by **queens**. **Start** from the **first** row and for **each** row **place** queen at **different** columns and **check** for **clashes** with other queens. To check for clashes, iterate through all the rows of current column and both the diagonals. If it is **safe** to place queen in current column, **mark** the cell **occupied** in matrix mat\[\]\[\] and **move** to the **next** row. If at any row, there is **no safe** column to place the queen, **backtrack** to **previous** row and place the queen in other safe column and again check for the next row.

Below given is the **recursive tree** of the above approach:

![](https://media.geeksforgeeks.org/wp-content/uploads/20230814111826/Backtracking.png)Recursive tree for N Queen problem

Below given is the implementation:

Loading Playground...

C++`
`

```
// C++ Program to solve the n-queens problem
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
// Function to check if it is safe to place
```

```
// the queen at board[row][col]
```

```
int isSafe(vector<vector<int>>& mat,
```

```
                    int row, int col) {
```

```
    int n = mat.size();
```

```
    int i, j;
```

```
​
```

```
    // Check this col on upper side
```

```
    for (i = 0; i < row; i++)
```

```
        if (mat[i][col])
```

```
            return 0;
```

```
​
```

```
    // Check upper diagonal on left side
```

```
    for (i = row-1, j = col-1; i >= 0 &&
```

```
         j >= 0; i--, j--)
```

```
        if (mat[i][j])
```

```
            return 0;
```

```
​
```

```
    // Check upper diagonal on right side
```

```
    for (i = row-1, j = col+1; j < n &&
```

```
         i >= 0; i--, j++)
```

```
        if (mat[i][j])
```

```
            return 0;
```

```
​
```

```
    return 1;
```

```
}
```

```
​
```

```
int placeQueens(int row, vector<vector<int>>& mat) {
```

```
    int n = mat.size();
```

```
​
```

```
    // base case: If all queens are placed
```

```
    // then return true
```

```
    if(row == n) return 1;
```

```
​
```

```
    // Consider the row and try placing
```

```
    // queen in all columns one by one
```

```
    for(int i = 0; i < n; i++){
```

```
​
```

```
        // Check if the queen can be placed
```

```
        if(isSafe(mat, row, i)){
```

```
            mat[row][i] = 1;
```

```
            if(placeQueens(row + 1, mat))
```

```
                return 1;
```

```
            mat[row][i] = 0;
```

```
        }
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

```
​
```

```
// Function to find the solution
```

```
// to the N-Queens problem
```

```
vector<int> nQueen(int n) {
```

```
​
```

```
    // Initialize the board
```

```
    vector<vector<int>> mat(n, vector<int>(n, 0));
```

```
​
```

```
    // If the solution exists
```

```
    if(placeQueens(0, mat)){
```

```
​
```

```
        // to store the columns of the queens
```

```
        vector<int> ans;
```

```
        for(int i = 0; i < n; i++){
```

```
            for(int j = 0; j < n; j++){
```

```
                if(mat[i][j]){
```

```
                    ans.push_back(j + 1);
```

```
                }
```

```
            }
```

```
        }
```

```
        return ans;
```

```
    }
```

```
    else return {-1};
```

```
}
```

```
​
```

```
int main() {
```

```
    int n = 4;
```

```
    vector<int> ans = nQueen(n);
```

```
    for(auto i: ans){
```

```
        cout << i << " ";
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
2 4 1 3
```

**Time Complexity:** O(n\*n!)

**Auxiliary Space:** O(n2)

### \[Optimized Approach\] - O(n!) Time and O(n) Space

> The above approach can be optimized by reducing the time required to check for clashes using **isSafe()** function. The idea is not to check every element in both the diagonals, instead use the property of diagonals:
>
> - The sum of **i** and **j** is constant and unique for each right diagonal, where **i** is the row of elements and **j** is the column of elements.
> - The difference between **i** and **j** is constant and unique for each left diagonal, where **i** and **j** are row and column of element respectively.

> To do so, create three arrays **cols\[\], rightDiagonal\[\]** and **leftDiagonal\[\]** to mark the index of columns, left diagonal and right diagonals occupied by queens. For any cell, if all three arrays have value 0, we can place the queen at that cell.

Below is the implementation:

Loading Playground...

C++`
`

```
// C++ Program to solve the n-queens problem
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
int placeQueens(int i, vector<int> &cols, vector<int> &leftDiagonal,
```

```
                     vector<int> &rightDiagonal, vector<int> &cur) {
```

```
    int n = cols.size();
```

```
​
```

```
    // base case: If all queens are placed
```

```
    // then return true
```

```
    if(i == n) return 1;
```

```
​
```

```
    // Consider the row and try placing
```

```
    // queen in all columns one by one
```

```
    for(int j = 0; j < n; j++){
```

```
​
```

```
        // Check if the queen can be placed
```

```
        if(cols[j] || rightDiagonal[i + j] ||
```

```
                        leftDiagonal[i - j + n - 1])
```

```
            continue;
```

```

```

```
        // mark the cell occupied
```

```
        cols[j] = 1;
```

```
        rightDiagonal[i+j] = 1;
```

```
        leftDiagonal[i - j + n - 1] = 1;
```

```
        cur.push_back(j+1);
```

```
​
```

```
        if(placeQueens(i + 1, cols, leftDiagonal, rightDiagonal, cur))
```

```
            return 1;
```

```
​
```

```
        // remove the queen from current cell
```

```
        cur.pop_back();
```

```
        cols[j] = 0;
```

```
        rightDiagonal[i+j] = 0;
```

```
        leftDiagonal[i - j + n - 1] = 0;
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

```
​
```

```
// Function to find the solution
```

```
// to the N-Queens problem
```

```
vector<int> nQueen(int n) {
```

```
​
```

```
    // array to mark the occupied cells
```

```
    vector<int> cols(n, 0);
```

```
    vector<int> leftDiagonal(n*2, 0);
```

```
    vector<int> rightDiagonal(n*2, 0);
```

```
    vector<int> cur;
```

```
​
```

```
    // If the solution exists
```

```
    if(placeQueens(0, cols, leftDiagonal, rightDiagonal, cur))
```

```
        return cur;
```

```

```

```
    else return {-1};
```

```
}
```

```
​
```

```
int main() {
```

```
    int n = 4;
```

```
    vector<int> ans = nQueen(n);
```

```
    for(auto i: ans){
```

```
        cout << i << " ";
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
2 4 1 3
```

**Time Complexity:** O(n!)

**Auxiliary Space:** O(n)

**Related Articles:**

- [Printing all solutions in N-Queen Problem](https://www.geeksforgeeks.org/dsa/printing-solutions-n-queen-problem/)

Instream Video Player

Let us talk about this popular problem called n queen problem. We are given a number n,

Video Player is loading.

Play Video

Play

Mute

Current Time 0:00

/

Duration 0:00

Loaded: 0%

0:00

Stream Type LIVE

Seek to live, currently behind liveLIVE

Remaining Time -0:00

1x

Playback Rate

- 2x
- 1.5x
- 1.25x
- 1x, selected
- 0.5x

Chapters

- Chapters

Descriptions

- descriptions off, selected

Captions

- captions settings, opens captions settings dialog
- captions off
- English, selected

Audio Track

Picture-in-PictureFullscreen

This is a modal window.

The media could not be loaded, either because the server or network failed or because the format is not supported.

Beginning of dialog window. Escape will cancel and close the window.

TextColorWhiteBlackRedGreenBlueYellowMagentaCyanTransparencyOpaqueSemi-TransparentBackgroundColorBlackWhiteRedGreenBlueYellowMagentaCyanTransparencyOpaqueSemi-TransparentTransparentWindowColorBlackWhiteRedGreenBlueYellowMagentaCyanTransparencyTransparentSemi-TransparentOpaque

Font Size50%75%100%125%150%175%200%300%400%Text Edge StyleNoneRaisedDepressedUniformDropshadowFont FamilyProportional Sans-SerifMonospace Sans-SerifProportional SerifMonospace SerifCasualScriptSmall Caps

Reset restore all settings to the default valuesDone

Close Modal Dialog

End of dialog window.

N Queen Problem

Comment


More info

[K](https://www.geeksforgeeks.org/user/kartik/)

[kartik](https://www.geeksforgeeks.org/user/kartik/)

Follow

261

Improve

Article Tags :

- [Backtracking](https://www.geeksforgeeks.org/category/dsa/algorithm/backtracking/)
- [DSA](https://www.geeksforgeeks.org/category/dsa/)
- [Amazon](https://www.geeksforgeeks.org/tag/amazon/)
- [Twitter](https://www.geeksforgeeks.org/tag/twitter/)
- [Accolite](https://www.geeksforgeeks.org/tag/accolite/)
- [MAQ Software](https://www.geeksforgeeks.org/tag/maq-software/)
- [Visa](https://www.geeksforgeeks.org/tag/visa/)
- [Amdocs](https://www.geeksforgeeks.org/tag/amdocs/)
- [chessboard-problems](https://www.geeksforgeeks.org/tag/chessboard-problems/)

+5 More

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

Like261

![Lightbox](https://www.geeksforgeeks.org/dsa/n-queen-problem-backtracking-3/)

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