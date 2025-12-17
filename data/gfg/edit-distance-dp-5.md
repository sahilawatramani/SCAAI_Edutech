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

[Open In App](https://geeksforgeeksapp.page.link/?link=https://www.geeksforgeeks.org/edit-distance-dp-5/?type%3Darticle%26id%3D13178&apn=free.programming.programming&isi=1641848816&ibi=org.geeksforgeeks.GeeksforGeeksDev&efr=1)

# Edit Distance

Last Updated : 23 Jul, 2025

Comments

Improve

Suggest changes

290 Likes

Like

Report

Given two strings **s1** and **s2** and below operations that can be performed on **s1**. The task is to find the **minimum number of edits (operations)** to convert ' **s1**' into ' **s2**'.

- **Insert**: Insert any character before or after any index of **s1**
- **Remove:** Remove a character of **s1**
- **Replace:** Replace a character at any index of **s1** with some other character.

**Note:** All of the above operations are of equal cost.

**Examples:**

> **Input:** s1 = "geek", s2 = "gesek"
>
> **Output:** 1
>
> **Explanation:** We can convert s1 into s2 by inserting an 's' between two consecutive 'e' in s1.
>
> **Input:** s1 = "gfg", s2 = "gfg"
>
> **Output:** 0
>
> **Explanation:** Both strings are same.
>
> **Input:** s1 = "abcd", s2 = "bcfe"
>
> **Output:** 3
>
> **Explanation:** We can convert s1 into s2 by removing 'a', replacing 'd' with 'f' and inserting 'e' at the end.

[Try it on GfG Practice \\
\\
![redirect icon](https://media.geeksforgeeks.org/auth-dashboard-uploads/Group-arrow.svg)](https://www.geeksforgeeks.org/problems/edit-distance3702/1)

**Illustration of Edit Distance:**

> Let's suppose we have **s1="GEEXSFRGEEKKS"** and **s2="GEEKSFORGEEKS"**
>
> Now to convert **s1** into **s2** we would require **3** minimum operations:
>
> Operation 1: Replace ' **X**' to ' **K**'
>
> Operation 2: Insert ' **O**' between ' **F**' and ' **R**'
>
> Operation 3: Remove second last character i.e. ' **K**'
>
> Refer the below image for better understanding.
>
> ![Edit-Distance-Illustration-(1)-copy](https://media.geeksforgeeks.org/wp-content/uploads/20240318125905/Edit-Distance-Illustration-(1)-copy.webp)

### \[Naive Approach\] Using Recursion-O(3^(m+n)) time and space O(m\*n)

> The idea is to process all characters one by one starting from either from **left** or **right** sides of both strings.
>
> Let us process from the **right end** of the strings, there are two possibilities for every pair of characters being traversed, either they **match** or they **don't match**. If last characters of both string matches then we simply recursively calculate the **answer** for rest of part of the strings. When last characters do not match, we perform all three operations to match the last characters, i.e. **insert, replace, and remove.** And then recursively calculate the result for the remaining part of the string. Upon completion of these operations, we will select the minimum **answer** and add 1 to it.
>
> Below is the **recursive tree** for this problem considering the case when the last characters never match.
>
> ![](https://media.geeksforgeeks.org/wp-content/uploads/20230810124630/Recursion-Tree-for-Edit-Distance-(1).png)
>
> When the last characters of strings matches. Make a recursive call **editDistance(m-1, n-1)** to calculate the answer for remaining part of the strings.
>
> When the last characters of strings don't matches. Make three recursive calls as show below:
>
> - Insert s2\[n-1\] at last of s1 : editDistance(m, n-1)
> - Replace s1\[m-1\] with s2\[n-1\] : editDistance(m-1, n-1)
> - Remove s1\[m-1\] : editDistance(m-1, n)

### **Recurrence Relations for Edit Distance:**

> - **Case 1**: When the last character of both the strings are same. **editDistance(s1, s2, m, n) = editDistance(s1, s2, m-1, n-1)**
> - **Case 2**: When the last characters are different
>   - **editDistance(s1, s2, m, n) = 1 + Minimum{ editDistance(s1, s2 ,m,n-1), editDistance(s1, s2 ,m-1, n), editDistance(s1, s2 , m-1, n-1)}**

### **Base Case for Edit Distance**:

> - **Case 1**: When **s1** becomes empty i.e. m **=0**
>   - **return n**, as it require n insertions to convert an empty string to **s2** of size **n**
> - **Case 2**: When s2 becomes empty i.e. n **=0**
>   - **return m**, as it require m removals to convert s1 of size **m** to an empty string.

Loading Playground...

C++`
`

```
// A Naive recursive C++ program to find minimum number
```

```
// of operations to convert s1 to s2
```

```
#include <iostream>
```

```
#include <string>
```

```
#include <algorithm>
```

```
using namespace std;
```

```
​
```

```
// Recursive function to find number of operations
```

```
// needed to convert s1 into s2.
```

```
int editDistRec(string& s1, string& s2, int m, int n) {
```

```

```

```
    // If first string is empty, the only option is to
```

```
    // insert all characters of second string into first
```

```
    if (m == 0) return n;
```

```
​
```

```
    // If second string is empty, the only option is to
```

```
    // remove all characters of first string
```

```
    if (n == 0) return m;
```

```
​
```

```
    // If last characters of two strings are same, nothing
```

```
    // much to do. Get the count for
```

```
    // remaining strings.
```

```
    if (s1[m - 1] == s2[n - 1])
```

```
      return editDistRec(s1, s2, m - 1, n - 1);
```

```
​
```

```
    // If last characters are not same, consider all three
```

```
    // operations on last character of first string,
```

```
    // recursively compute minimum cost for all three
```

```
    // operations and take minimum of three values.
```

```
    return 1 + min({editDistRec(s1, s2, m, n - 1),
```

```
                    editDistRec(s1, s2, m - 1, n),
```

```
                    editDistRec(s1, s2, m - 1, n - 1)});
```

```
}
```

```
​
```

```
// Wrapper function to initiate the recursive calculation
```

```
int editDistance(string& s1, string& s2) {
```

```
    return editDistRec(s1, s2, s1.length(), s2.length());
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

```

```
    string s1 = "abcd";
```

```
    string s2 = "bcfe";
```

```
​
```

```
    cout << editDistance(s1, s2);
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

CJavaPythonC#JavaScript

**Output**

```
3
```

### \[Better Approach 1\] Using Top-Down DP (Memoization) - O(m\*n) time and O(m\*n) space

> In the above recursive approach, there are several overlapping subproblems:
>
> **editDist(m-1, n-1)** is called Three times
>
> **editDist(m-1, n-2)** is called Two times
>
> **editDist(m-2, n-1)** is called Two times. And so on...
>
> So, we can use Memoization to store the result of each subproblems to avoid recalculating the result again and again.
>
> Below is the illustration of overlapping subproblems during the recursion.
>
> ![](https://media.geeksforgeeks.org/wp-content/uploads/20230811122046/Overlapping-subproblems-in-the-Edit-Distance.png)

Loading Playground...

C++`
`

```
// C++ program to find minimum number
```

```
// of operations to convert s1 to s2
```

```
#include <iostream>
```

```
#include <algorithm>
```

```
#include <vector>
```

```
using namespace std;
```

```
​
```

```
// Recursive function to find number of operations
```

```
// needed to convert s1 into s2.
```

```
int editDistRec(string& s1, string& s2, int m, int n, vector<vector<int>> &memo) {
```

```

```

```
    // If first string is empty, the only option is to
```

```
    // insert all characters of second string into first
```

```
    if (m == 0) return n;
```

```
​
```

```
    // If second string is empty, the only option is to
```

```
    // remove all characters of first string
```

```
    if (n == 0) return m;
```

```

```

```
    // If value is memoized
```

```
    if (memo[m][n]!=-1) return memo[m][n];
```

```
​
```

```
    // If last characters of two strings are same, nothing
```

```
    // much to do. Get the count for
```

```
    // remaining strings.
```

```
    if (s1[m - 1] == s2[n - 1])
```

```
      return memo[m][n] = editDistRec(s1, s2, m - 1, n - 1, memo);
```

```
​
```

```
    // If last characters are not same, consider all three
```

```
    // operations on last character of first string,
```

```
    // recursively compute minimum cost for all three
```

```
    // operations and take minimum of three values.
```

```
    return memo[m][n] =
```

```
            1 + min({editDistRec(s1, s2, m, n - 1, memo),
```

```
                    editDistRec(s1, s2, m - 1, n, memo),
```

```
                    editDistRec(s1, s2, m - 1, n - 1, memo)});
```

```
}
```

```
​
```

```
// Wrapper function to initiate the recursive calculation
```

```
int editDistance(string& s1, string& s2) {
```

```
    int m = s1.length(), n = s2.length();
```

```
    vector<vector<int>> memo(m+1, vector<int>(n+1, -1));
```

```
    return editDistRec(s1, s2, m, n, memo);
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

```

```
    string s1 = "abcd";
```

```
    string s2 = "bcfe";
```

```
​
```

```
    cout << editDistance(s1, s2);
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
3
```

### \[Better Approach 2\] Using Bottom-Up DP (Tabulation)-O(m\*n) time and O(m\*n) space

> Use a tableto store solutions of subproblems to avoiding recalculate the same subproblems multiple times. By doing this, if same subproblems repeated during, we retrieve the solutions from the table itself.

Below are the steps to convert the recursive approach to Bottom up approach:

**1\. Choosing Dimensions of Table:** The state of smaller sub-problems depends on the input parameters **m** and **n** because at least one of them will decrease after each recursive call. So we need to construct a 2D table **dp\[\]\[\]** to store the solution of the sub-problems.

**2\. Choosing Correct size of Table:** The range of parameters goes from 0 to m and 0 to n. So we choose dimensions as **(m + 1)\*(n + 1)**

**3\. Filling the table:** It consist of two stages, table initialisation and building the solution from the smaller subproblems:

- **Table initialisation:** Before building the solution, we need to initialise the table with the known values i.e. base case. Here **m = 0** and **n = 0** is the situation of the base case, so we initialise first-column **dp\[i\]\[0\]** with **i** and first-row **dp\[0\]\[j\]** with **j**.
- **Building the solution of larger problems from the smaller subproblems:** We can easily define the iterative structure by using the recursive structure of the above recursive solution.

> - **if (s1\[i - 1\] == s2\[j - 1\])** dp\[i\]\[j\] = dp\[i - 1\]\[j - 1\];
> - **if (s1\[i - 1\] != s2\[j - 1\])** dp\[i\]\[j\] = 1 + min(dp\[i\]\[j - 1\], dp\[i - 1\]\[j\], dp\[i - 1\]\[j - 1\]);

**4\. Returning final solution:** After filling the table iteratively, our final solution gets stored at the bottom right corner of the 2-D table i.e. we return dp\[m\]\[n\] as an output.

**Illustration:**

![Edit-Distance-1.webp](https://media.geeksforgeeks.org/wp-content/uploads/20250308152756598467/Edit-Distance-1.webp)![Edit-Distance-1.webp](https://media.geeksforgeeks.org/wp-content/uploads/20250308152756598467/Edit-Distance-1.webp)

![Edit-Distance-2.webp](https://media.geeksforgeeks.org/wp-content/uploads/20250308152756598467/Edit-Distance-1.webp)![Edit-Distance-2.webp](https://media.geeksforgeeks.org/wp-content/uploads/20250308152756598467/Edit-Distance-1.webp)

![Edit-Distance-3.webp](https://media.geeksforgeeks.org/wp-content/uploads/20250308152756598467/Edit-Distance-1.webp)![Edit-Distance-3.webp](https://media.geeksforgeeks.org/wp-content/uploads/20250308152756598467/Edit-Distance-1.webp)

![Edit-Distance-4.webp](https://media.geeksforgeeks.org/wp-content/uploads/20250308152756598467/Edit-Distance-1.webp)![Edit-Distance-4.webp](https://media.geeksforgeeks.org/wp-content/uploads/20250308152756598467/Edit-Distance-1.webp)

![Edit-Distance-5.webp](https://media.geeksforgeeks.org/wp-content/uploads/20250308152756598467/Edit-Distance-1.webp)![Edit-Distance-5.webp](https://media.geeksforgeeks.org/wp-content/uploads/20250308152756598467/Edit-Distance-1.webp)

![Edit-Distance-6.webp](https://media.geeksforgeeks.org/wp-content/uploads/20250308152756598467/Edit-Distance-1.webp)![Edit-Distance-6.webp](https://media.geeksforgeeks.org/wp-content/uploads/20250308152756598467/Edit-Distance-1.webp)

![Edit-Distance-7.webp](https://media.geeksforgeeks.org/wp-content/uploads/20250308152756598467/Edit-Distance-1.webp)![Edit-Distance-7.webp](https://media.geeksforgeeks.org/wp-content/uploads/20250308152756598467/Edit-Distance-1.webp)

PreviousPlayNext1 / 7

Loading Playground...

C++`
`

```
// C++ program to find minimum number
```

```
// of operations to convert s1 to s2
```

```
#include <iostream>
```

```
#include <vector>
```

```
#include <algorithm>
```

```
using namespace std;
```

```
​
```

```
int editDistance(string &s1, string &s2) {
```

```

```

```
    int m = s1.length();
```

```
    int n = s2.length();
```

```
​
```

```
    // Create a table to store results of subproblems
```

```
    vector<vector<int>> dp(m + 1, vector<int>(n + 1));
```

```
​
```

```
    // Fill the known entries in dp[][]
```

```
    // If one string is empty, then answer
```

```
    // is length of the other string
```

```
    for (int i = 0; i <= m; i++)
```

```
        dp[i][0] = i;
```

```
    for (int j = 0; j <= n; j++)
```

```
        dp[0][j] = j;
```

```
​
```

```
    // Fill the rest of dp[][]
```

```
    for (int i = 1; i <= m; i++) {
```

```
        for (int j = 1; j <= n; j++) {
```

```
            if (s1[i - 1] == s2[j - 1])
```

```
                dp[i][j] = dp[i - 1][j - 1];
```

```
            else
```

```
                dp[i][j] = 1 + min({dp[i][j - 1],
```

```
                                 dp[i - 1][j],
```

```
                                 dp[i - 1][j - 1]});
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
    return dp[m][n];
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
    string s1 = "abcd";
```

```
    string s2 = "bcfe";
```

```
​
```

```
    cout << editDistance(s1, s2);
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
3
```

### **\[Expected Approach 1\] Using Space Optimised DP-O(m\*n) time and space O(n)**

> To fill a row in **DP** array we require only one row i.e. the upper row. For example, if we are filling the row where **i=10** in **DP** array then we require only values of **9th** row. So we create two one dimensional arrays, prev\[\] and curr\[\]. The array prev\[\] stores values of row i-1 and the array curr\[\] stores values of the current row i. This approach reduces the space complexity from **O(m\*n) to O(n)**

Loading Playground...

C++`
`

```
// C++ program to find minimum number
```

```
// of operations to convert s1 to s2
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
int editDistance(string &s1, string &s2) {
```

```

```

```
    int m = s1.size();
```

```
    int n = s2.size();
```

```

```

```
    // prev stores results for (i-1) th row
```

```
    // and curr for i-th row
```

```
    vector<int> prev(n + 1, 0), curr(n + 1, 0);
```

```
​
```

```
    // For 0-th row
```

```
    for (int j = 0; j <= n; j++)
```

```
        prev[j] = j;
```

```
​
```

```
    // Rest of the rows
```

```
    for (int i = 1; i <= m; i++)
```

```
    {
```

```
        curr[0] = i;  // j = 0
```

```
        for (int j = 1; j <= n; j++)
```

```
        {
```

```
            if (s1[i - 1] == s2[j - 1])
```

```
                curr[j] = prev[j - 1];
```

```
            else
```

```
                curr[j] = 1 + min({curr[j - 1], prev[j], prev[j - 1]});
```

```
        }
```

```
        prev = curr;
```

```
    }
```

```
    return prev[n];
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
    string s1 = "abcd";
```

```
    string s2 = "bcfe";
```

```
​
```

```
    cout << editDistance(s1, s2);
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
3
```

### \[Expected Approach 2\] Using Space Optimised DP – O(m\*n) Time and O(n) Space

> In the previous approach The curr\[\] array is updated using 3 values only :
>
> **Value 1: curr\[j\] = prev\[j-1\]** when s1\[i-1\] is equal to s2\[j-1\]
>
> **Value 2: curr\[j\] = prev\[j\]** when s1\[i-1\] is not equal to s2\[j-1\]
>
> **Value 3: curr\[j\] = curr\[j-1\]** when s1\[i-1\] is not equal to s2\[j-1\]
>
> By keeping the track of these three values we can achiever our task using only a single 1-D array

Loading Playground...

C++`
`

```
// C++ program to find minimum number
```

```
// of operations to convert s1 to s2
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
int editDistance(string &s1, string &s2) {
```

```
    int m = s1.size();
```

```
    int n = s2.size();
```

```

```

```
    // Stores dp[i-1][j-1]
```

```
    int prev;
```

```
    vector<int> curr(n + 1, 0);
```

```
​
```

```
    for (int j = 0; j <= n; j++)
```

```
        curr[j] = j;
```

```

```

```
    for (int i = 1; i <= m; i++) {
```

```
        prev = curr[0];
```

```
        curr[0] = i;
```

```
        for (int j = 1; j <= n; j++) {
```

```
            int temp = curr[j];
```

```
            if (s1[i - 1] == s2[j - 1])
```

```
                curr[j] = prev;
```

```
            else
```

```
                curr[j] = 1 + min({curr[j - 1], prev, curr[j]});
```

```
            prev = temp;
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
    return curr[n];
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
    string s1 = "abcd";
```

```
    string s2 = "bcfe";
```

```
​
```

```
    cout << editDistance(s1, s2);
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
3
```

### **Real-World Applications of Edit Distance**

- Spell Checking and Auto-Correction
- DNA Sequence Alignment
- Plagiarism Detection
- Natural Language Processing
- Version Control Systems
- String Matching

### **Edit Distance and Longest Common Subsequence**

If we do not consider the replace operation, then edit distance problem is same as the [Longest Common Subsequence](https://www.geeksforgeeks.org/dsa/longest-common-subsequence-dp-4/) (LCS) problem. With only insert and delete operations allowed, the edit distance between two strings is ( M + N - 2\* LCS)

### **Interview Question based on Edit Distance**

You may refer [edit distance based articles](https://www.geeksforgeeks.org/dsa/edit-distance-dp-5/) to know interview based questions based on edit distance.

### Related Articles

[Longest Common Subsequence](https://www.geeksforgeeks.org/dsa/longest-common-subsequence-dp-4/)

Instream Video Player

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

HLS playlist request error at URL: https://videos.geeksforgeeks.org/hls/76bf14b4bacf625d3ad728cb4b99a247gfg-40520240516174345.m3u8.

Beginning of dialog window. Escape will cancel and close the window.

TextColorWhiteBlackRedGreenBlueYellowMagentaCyanTransparencyOpaqueSemi-TransparentBackgroundColorBlackWhiteRedGreenBlueYellowMagentaCyanTransparencyOpaqueSemi-TransparentTransparentWindowColorBlackWhiteRedGreenBlueYellowMagentaCyanTransparencyTransparentSemi-TransparentOpaque

Font Size50%75%100%125%150%175%200%300%400%Text Edge StyleNoneRaisedDepressedUniformDropshadowFont FamilyProportional Sans-SerifMonospace Sans-SerifProportional SerifMonospace SerifCasualScriptSmall Caps

Reset restore all settings to the default valuesDone

Close Modal Dialog

End of dialog window.

Edit Distance \| DSA Problem

Comment


More info

[K](https://www.geeksforgeeks.org/user/kartik/)

[kartik](https://www.geeksforgeeks.org/user/kartik/)

Follow

290

Improve

Article Tags :

- [Dynamic Programming](https://www.geeksforgeeks.org/category/dsa/algorithm/dynamic-programming/)
- [DSA](https://www.geeksforgeeks.org/category/dsa/)
- [Amazon](https://www.geeksforgeeks.org/tag/amazon/)
- [edit-distance](https://www.geeksforgeeks.org/tag/edit-distance/)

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

Like290

![Lightbox](https://www.geeksforgeeks.org/dsa/edit-distance-dp-5/)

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