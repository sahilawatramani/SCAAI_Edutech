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

[Open In App](https://geeksforgeeksapp.page.link/?link=https://www.geeksforgeeks.org/longest-common-subsequence-dp-4/?type%3Darticle%26id%3D12998&apn=free.programming.programming&isi=1641848816&ibi=org.geeksforgeeks.GeeksforGeeksDev&efr=1)

# Longest Common Subsequence (LCS)

Last Updated : 23 Jul, 2025

Comments

Improve

Suggest changes

418 Likes

Like

Report

Given two strings, **s1** and **s2**, the task is to find the length of the Longest Common Subsequence. If there is no **common subsequence**, return `0`. A **subsequence** is a string generated from the original string by deleting 0 or more characters, without changing the relative order of the remaining characters.

For example, subsequences of "ABC" are "", "A", "B", "C", "AB", "AC", "BC" and "ABC". In general, a string of length **n** has **2** ****n**** subsequences.

**Examples:**

> **Input:** s1 = "ABC", s2 = "ACD"
>
> **Output:** 2
>
> **Explanation:** The longest subsequence which is present in both strings is "AC".
>
> **Input:** s1 = "AGGTAB", s2 = "GXTXAYB"
>
> **Output:** 4
>
> **Explanation:** The longest common subsequence is "GTAB".
>
> **Input:** s1 = "ABC", s2 = "CBA"
>
> **Output:** 1
>
> **Explanation:** There are three longest common subsequences of length 1, "A", "B" and "C".

[Try it on GfG Practice \\
\\
![redirect icon](https://media.geeksforgeeks.org/auth-dashboard-uploads/Group-arrow.svg)](https://www.geeksforgeeks.org/problems/longest-common-subsequence-1587115620/1)

Table of Content

- [\[Naive Approach\] Using Recursion - O(2 ^ min(m, n)) Time and O(min(m, n)) Space](https://www.geeksforgeeks.org/dsa/longest-common-subsequence-dp-4/#naive-approach-using-recursion-o2minm-n-time-and-om-n-space)
- [\[Better Approach\] Using Memoization - O(m \* n) Time and O(m \* n) Space](https://www.geeksforgeeks.org/dsa/longest-common-subsequence-dp-4/#better-approach-using-memoization-om-n-time-and-om-n-space)
- [\[Expected Approach 1\] Using Bottom-Up DP (Tabulation) - O(m \* n) Time and O(m \* n) Space](https://www.geeksforgeeks.org/dsa/longest-common-subsequence-dp-4/#expected-approach-using-bottomup-dp-tabulation-om-n-time-and-om-n-space)
- [\[Expected Approach 2\] Using Bottom-Up DP (Space-Optimization):](https://www.geeksforgeeks.org/dsa/longest-common-subsequence-dp-4/#expected-approach-2-using-bottomup-dp-spaceoptimization)
- [Applications of LCS](https://www.geeksforgeeks.org/dsa/longest-common-subsequence-dp-4/#applications-of-lcs)
- [Problems based on LCS](https://www.geeksforgeeks.org/dsa/longest-common-subsequence-dp-4/#problems-based-on-lcs)

### \[Naive Approach\] Using Recursion - O(2 ^ min(m, n)) Time and O(min(m, n)) Space

> The idea is to compare the last characters of **s1** and **s2**. While comparing the strings **s1** and **s2** two cases arise:
>
> 1. **Match** : Make the recursion call for the remaining strings (strings of lengths **m-1** and **n-1**) and add 1 to result.
> 2. **Do not Match** : Make two recursive calls. First for lengths **m-1** and **n**, and second for **m** and **n-1.** Take the maximum of two results.
>
> **Base case** : If any of the strings become empty, we return 0.

**For example**, consider the input strings s1 = "ABX" and s2 = "ACX".

> LCS("ABX", "ACX") = 1 + LCS("AB", "AC") \[Last Characters Match\]
>
> LCS("AB", "AC") = max( LCS("A", "AC") , LCS("AB", "A") ) \[Last Characters Do Not Match\]
>
> LCS("A", "AC") = max( LCS("", "AC") , LCS("A", "A") ) = max(0, 1 + LCS("", "")) = 1
>
> LCS("AB", "A") = max( LCS("A", "A") , LCS("AB", "") ) = max( 1 + LCS("", "", 0)) = 1
>
> So overall result is1 + 1 **= 2**

Loading Playground...

C++`
`

```
// A Naive recursive implementation of LCS problem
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
// Returns length of LCS for s1[0..m-1], s2[0..n-1]
```

```
int lcsRec(string &s1, string &s2,int m,int n) {
```

```

```

```
    // Base case: If either string is empty, the length of LCS is 0
```

```
    if (m == 0 || n == 0)
```

```
        return 0;
```

```
​
```

```
    // If the last characters of both substrings match
```

```
    if (s1[m - 1] == s2[n - 1])
```

```

```

```
        // Include this character in LCS and recur for remaining substrings
```

```
        return 1 + lcsRec(s1, s2, m - 1, n - 1);
```

```
​
```

```
    else
```

```
        // If the last characters do not match
```

```
        // Recur for two cases:
```

```
        // 1. Exclude the last character of s1
```

```
        // 2. Exclude the last character of s2
```

```
        // Take the maximum of these two recursive calls
```

```
        return max(lcsRec(s1, s2, m, n - 1), lcsRec(s1, s2, m - 1, n));
```

```
}
```

```
int lcs(string &s1,string &s2){
```

```

```

```
    int m = s1.size(), n = s2.size();
```

```
    return lcsRec(s1,s2,m,n);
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
    string s1 = "AGGTAB";
```

```
    string s2 = "GXTXAYB";
```

```
    int m = s1.size();
```

```
    int n = s2.size();
```

```
​
```

```
    cout << lcs(s1, s2) << endl;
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
4

```

### \[Better Approach\] Using Memoization (Top Down DP) - O(m \* n) Time and O(m \* n) Space

> To optimize the recursive solution, we use a **2D memoization table** of size (m+1)×(n+1)(m+1) \\times (n+1)(m+1)×(n+1), initialized to −1-1−1 to track computed values. Before making recursive calls, we check this table to avoid redundant computations of overlapping subproblems. This prevents repeated calculations, improving efficiency through **memoization or tabulation**.

![Longest-Common-Subsequence](https://media.geeksforgeeks.org/wp-content/uploads/20240806161758/Longest-Common-Subsequence.webp)Overlapping Subproblems in Longest Common Subsequence

Loading Playground...

C++`
`

```
// C++ implementation of Top-Down DP
```

```
// of LCS problem
```

```
#include <bits/stdc++.h>
```

```
using namespace std;
```

```
// Returns length of LCS for s1[0..m-1], s2[0..n-1]
```

```
int lcsRec(string &s1, string &s2, int m, int n, vector<vector<int>> &memo) {
```

```
​
```

```
    // Base Case
```

```
    if (m == 0 || n == 0)
```

```
        return 0;
```

```
​
```

```
    // Already exists in the memo table
```

```
    if (memo[m][n] != -1)
```

```
        return memo[m][n];
```

```
​
```

```
    // Match
```

```
    if (s1[m - 1] == s2[n - 1])
```

```
        return memo[m][n] = 1 + lcsRec(s1, s2, m - 1, n - 1, memo);
```

```
​
```

```
    // Do not match
```

```
    return memo[m][n] = max(lcsRec(s1, s2, m, n - 1, memo), lcsRec(s1, s2, m - 1, n, memo));
```

```
}
```

```
int lcs(string &s1,string &s2){
```

```
    int m = s1.length();
```

```
    int n = s2.length();
```

```
    vector<vector<int>> memo(m + 1, vector<int>(n + 1, -1));
```

```
    return lcsRec(s1, s2, m, n, memo);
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
    string s1 = "AGGTAB";
```

```
    string s2 = "GXTXAYB";
```

```
    cout << lcs(s1, s2) << endl;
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
4

```

### \[Expected Approach 1\] Using Bottom-Up DP (Tabulation) - O(m \* n) Time and O(m \* n) Space

> There are two parameters that change in the recursive solution and these parameters go from 0 to m and 0 to n. So we create a 2D dp array of size (m+1) x (n+1).
>
> - We first fill the known entries when m is 0 or n is 0.
> - Then we fill the remaining entries using the recursive formula.

Say the strings are **S1 = "AXTY"** and **S2 = "AYZX"**, Follow below :

![Longest-Common-Subsequence.webp](https://media.geeksforgeeks.org/wp-content/uploads/20240718100204/Longest-Common-Subsequence.webp)![Longest-Common-Subsequence.webp](https://media.geeksforgeeks.org/wp-content/uploads/20240718100204/Longest-Common-Subsequence.webp)

![Longest-Common-Subsequence-1.webp](https://media.geeksforgeeks.org/wp-content/uploads/20240718100202/Longest-Common-Subsequence-1.webp)![Longest-Common-Subsequence-1.webp](https://media.geeksforgeeks.org/wp-content/uploads/20240718100202/Longest-Common-Subsequence-1.webp)

![Longest-Common-Subsequence-2.webp](https://media.geeksforgeeks.org/wp-content/uploads/20240718100202/Longest-Common-Subsequence-2.webp)![Longest-Common-Subsequence-2.webp](https://media.geeksforgeeks.org/wp-content/uploads/20240718100202/Longest-Common-Subsequence-2.webp)

![Longest-Common-Subsequence-3.webp](https://media.geeksforgeeks.org/wp-content/uploads/20240718100203/Longest-Common-Subsequence-3.webp)![Longest-Common-Subsequence-3.webp](https://media.geeksforgeeks.org/wp-content/uploads/20240718100203/Longest-Common-Subsequence-3.webp)

![Longest-Common-Subsequence-4.webp](https://media.geeksforgeeks.org/wp-content/uploads/20240718100203/Longest-Common-Subsequence-4.webp)![Longest-Common-Subsequence-4.webp](https://media.geeksforgeeks.org/wp-content/uploads/20240718100203/Longest-Common-Subsequence-4.webp)

PreviousPauseNext1 / 5

Loading Playground...

C++`
`

```
#include <iostream>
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
// Returns length of LCS for s1[0..m-1], s2[0..n-1]
```

```
int lcs(string &s1, string &s2) {
```

```
    int m = s1.size();
```

```
    int n = s2.size();
```

```
​
```

```
    // Initializing a matrix of size (m+1)*(n+1)
```

```
    vector<vector<int>> dp(m + 1, vector<int>(n + 1, 0));
```

```
​
```

```
    // Building dp[m+1][n+1] in bottom-up fashion
```

```
    for (int i = 1; i <= m; ++i) {
```

```
        for (int j = 1; j <= n; ++j) {
```

```
            if (s1[i - 1] == s2[j - 1])
```

```
                dp[i][j] = dp[i - 1][j - 1] + 1;
```

```
            else
```

```
                dp[i][j] = max(dp[i - 1][j], dp[i][j - 1]);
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
    // dp[m][n] contains length of LCS for s1[0..m-1]
```

```
    // and s2[0..n-1]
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
    string s1 = "AGGTAB";
```

```
    string s2 = "GXTXAYB";
```

```
    cout << lcs(s1, s2) << endl;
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
4

```

### \[Expected Approach 2\] Using Bottom-Up DP (Space-Optimization):

One important observation in the above simple implementation is, in each iteration of the outer loop we only need values from all columns of the previous row. So there is no need to store all rows in our DP matrix, we can just store two rows at a time and use them. We can further optimize to use only one array.

> Please refer this post: [A Space Optimized Solution of LCS](https://www.geeksforgeeks.org/dsa/space-optimized-solution-lcs/)

### Applications of LCS

LCS is used to implement diff utility (find the difference between two data sources). It is also widely used by revision control systems such as Git for multiple changes made to a revision-controlled collection of files.

### Problems based on LCS

- [LCS of 3 Strings](https://www.geeksforgeeks.org/dsa/lcs-longest-common-subsequence-three-strings/)
- [Printing LCS](https://www.geeksforgeeks.org/dsa/printing-longest-common-subsequence/)
- [Longest Palindromic Subsequence](https://www.geeksforgeeks.org/dsa/longest-palindromic-subsequence-dp-12/)
- [Shortest Common Supersequence](https://www.geeksforgeeks.org/dsa/shortest-common-supersequence/)
- [Minimum Insertions and Deletions](https://www.geeksforgeeks.org/dsa/minimum-number-deletions-insertions-transform-one-string-another/)
- [Edit Distance](https://www.geeksforgeeks.org/dsa/edit-distance-dp-5/)
- [Minimum Insertions for Palindrome](https://www.geeksforgeeks.org/dsa/minimum-insertions-to-form-a-palindrome-dp-28/)
- [Longest Common Substring](https://www.geeksforgeeks.org/dsa/longest-common-substring-dp-29/)
- [Longest Palindromic Substring](https://www.geeksforgeeks.org/dsa/longest-palindromic-substring/)
- [Longest Repeated Subsequence](https://www.geeksforgeeks.org/dsa/longest-repeated-subsequence/)
- [Count Distinct Subsequences](https://www.geeksforgeeks.org/dsa/count-distinct-subsequences/)
- [Regular Expression Matching](https://www.geeksforgeeks.org/dsa/implementing-regular-expression-matching/)

### **Related Links:**

- [Print LCS of two Strings](https://www.geeksforgeeks.org/dsa/printing-longest-common-subsequence/)
- [Dynamic Programming](https://www.geeksforgeeks.org/competitive-programming/dynamic-programming/)
- [LCS and Edit Distance Dynamic](https://www.geeksforgeeks.org/dsa/edit-distance-and-lcs-longest-common-subsequence/)
- [Programming Practice Problems](https://www.geeksforgeeks.org/explore?page=1&category=Dynamic%20Programming&sortBy=submissions)

Instream Video Player

Video Player is loading.

Play Video

Play

Mute

Current Time 0:00

/

Duration 0:00

Loaded: 0%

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

HLS playlist request error at URL: https://videos.geeksforgeeks.org/hls/2450e4af7213e0682535471416bbb233gfg-LCSMadewithClipchamp20240821153722.m3u8.

Beginning of dialog window. Escape will cancel and close the window.

TextColorWhiteBlackRedGreenBlueYellowMagentaCyanTransparencyOpaqueSemi-TransparentBackgroundColorBlackWhiteRedGreenBlueYellowMagentaCyanTransparencyOpaqueSemi-TransparentTransparentWindowColorBlackWhiteRedGreenBlueYellowMagentaCyanTransparencyTransparentSemi-TransparentOpaque

Font Size50%75%100%125%150%175%200%300%400%Text Edge StyleNoneRaisedDepressedUniformDropshadowFont FamilyProportional Sans-SerifMonospace Sans-SerifProportional SerifMonospace SerifCasualScriptSmall Caps

Reset restore all settings to the default valuesDone

Close Modal Dialog

End of dialog window.

Longest Common Subsequence (LCS)

Comment


More info

[K](https://www.geeksforgeeks.org/user/kartik/)

[kartik](https://www.geeksforgeeks.org/user/kartik/)

Follow

418

Improve

Article Tags :

- [Strings](https://www.geeksforgeeks.org/category/dsa/data-structures/c-strings/)
- [Dynamic Programming](https://www.geeksforgeeks.org/category/dsa/algorithm/dynamic-programming/)
- [DSA](https://www.geeksforgeeks.org/category/dsa/)
- [Amazon](https://www.geeksforgeeks.org/tag/amazon/)
- [Hike](https://www.geeksforgeeks.org/tag/hike/)
- [FactSet](https://www.geeksforgeeks.org/tag/factset/)
- [subsequence](https://www.geeksforgeeks.org/tag/subsequence/)
- [LCS](https://www.geeksforgeeks.org/tag/lcs/)
- [strings](https://www.geeksforgeeks.org/tag/strings/)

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

Like418

![Lightbox](https://www.geeksforgeeks.org/dsa/longest-common-subsequence-dp-4/)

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