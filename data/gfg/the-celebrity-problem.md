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

[Open In App](https://geeksforgeeksapp.page.link/?link=https://www.geeksforgeeks.org/the-celebrity-problem/?type%3Darticle%26id%3D19622&apn=free.programming.programming&isi=1641848816&ibi=org.geeksforgeeks.GeeksforGeeksDev&efr=1)

# The Celebrity Problem

Last Updated : 25 Aug, 2025

Comments

Improve

Suggest changes

278 Likes

Like

Report

Given a square matrix **mat\[\]\[\]** of size **n x n**, where mat\[i\]\[j\] == 1 means person i knows person j, and mat\[i\]\[j\] == 0 means person i does not know person j, find the celebrity person where,

A celebrity is defined as someone who:

- Is known by everyone else
- Does not know anyone (except themselves)

Return the index of the celebrity if one exists, otherwise return -1.

**Note**: It is guaranteed that mat\[i\]\[i\] == 1 for all i

**Examples:**

> **Input:** mat\[\]\[\] = \[\[1, 1, 0\],\
>\
> \[0, 1, 0\],\
>\
> \[0, 1, 1\]\]
>
> **Output:** 1
>
> **Explanation:** 0th and 2nd person both know 1. Therefore, 1 is the celebrity.
>
> **Input:** mat\[\]\[\] = \[\[1, 1\],\
>\
> \[1, 1\]\]
>
> **Output:** -1
>
> **Explanation:** The two people at the party both know each other. None of them is a celebrity.
>
> **Input:** mat\[\]\[\] = \[\[1\]\]
>
> **Output:** 0

[Try it on GfG Practice \\
\\
![redirect icon](https://media.geeksforgeeks.org/auth-dashboard-uploads/Group-arrow.svg)](https://www.geeksforgeeks.org/problems/the-celebrity-problem/1)

Table of Content

- [\[Naive Approach\] Using Adjacency List - O(n^2) Time and O(n) Space](https://www.geeksforgeeks.org/dsa/the-celebrity-problem/#naive-approach-using-adjacency-list-on2-time-and-on-space)
- [\[Better Approach\] Using Stack - O(n) Time and O(n) Space](https://www.geeksforgeeks.org/dsa/the-celebrity-problem/#efficient-approach-using-stack-on-time-and-on-space)
- [\[Expected Approach\] Using Two Pointers - O(n) Time and O(1) Space](https://www.geeksforgeeks.org/dsa/the-celebrity-problem/#expected-approach-using-two-pointers-on-time-and-o1-space)

### \[Naive Approach\] Using Adjacency List - O(n2) Time and O(n) Space

> The idea is to model the problem as a directed graph where edges represent “knows” relationships.
>
> A celebrity, if present, will be the single vertex with **indegree = n** and **outdegree = 1**, meaning they are known by everyone else but does not know anyone (except themselves).

**Step by Step Implementation:**

- Create two arrays indegree and outdegree, to store the indegree and outdegree
- Run a nested loop, the outer loop from 0 to n and inner loop from 0 to n.
- For every pair i, j check if i knows j then increase the outdegree of i and indegree of j.
- For every pair i, j check if j knows i then increase the outdegree of j and indegree of i.
- Run a loop from 0 to n and find the id where the indegree is n and outdegree is 1.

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
​
```

```
using namespace std;
```

```
​
```

```
int celebrity(vector<vector<int>> & mat) {
```

```
    int n = mat.size();
```

```
​
```

```
    // indegree and outdegree array
```

```
    vector<int> indegree(n, 0), outdegree(n, 0);
```

```
​
```

```
    // query for all edges
```

```
    for (int i = 0; i < n; i++) {
```

```
        for (int j = 0; j < n; j++) {
```

```
            int x = mat[i][j];
```

```
​
```

```
            // set the degrees
```

```
            outdegree[i] += x;
```

```
            indegree[j] += x;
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
    // find a person with indegree n-1
```

```
    // and out degree 0
```

```
    for (int i = 0; i < n; i++)
```

```
        if (indegree[i] == n && outdegree[i] == 1)
```

```
            return i;
```

```
​
```

```
    return -1;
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
    vector<vector<int> > mat = {{ 1, 1, 0 },
```

```
                                { 0, 1, 0 },
```

```
                                { 0, 1, 1 }};
```

```
    cout << celebrity(mat);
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
1
```

### \[Better Approach\] Using Stack - O(n) Time and O(n) Space

> The idea is to use a stack to eliminate non-celebrities by comparing pairs. If one person knows the other, the first is discarded; otherwise, the second is discarded. Repeat until one candidate remains, then verify if they meet the celebrity conditions.

**Step by Step Implementation:**

- Create a stack and push all the ids in the stack.
- Run a loop while there are more than 1 element in the stack.
- Pop the top two elements from the stack (represent them as A and B)
- If A knows B, then A can't be a celebrity and push B in the stack. Else if A doesn't know B, then B can't be a celebrity push A in the stack.
- Assign the remaining element in the stack as the celebrity.
- Run a loop from 0 to n-1 and find the count of persons who knows the celebrity and the number of people whom the celebrity knows.

=\> If the count of persons who knows the celebrity is n-1 and the count of people whom the celebrity knows is 0 then return the id of the celebrity else return -1.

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
#include <stack>
```

```
​
```

```
using namespace std;
```

```
​
```

```
int celebrity(vector<vector<int>> & mat) {
```

```
    int n = mat.size();
```

```
    stack<int> st;
```

```
​
```

```
    // push everybody in stack
```

```
    for (int i = 0; i < n; i++)
```

```
        st.push(i);
```

```
​
```

```
    // find a potential celebrity
```

```
    while (st.size() > 1) {
```

```
​
```

```
        int a = st.top();
```

```
        st.pop();
```

```
​
```

```
        int b = st.top();
```

```
        st.pop();
```

```
​
```

```
        // if a knows b
```

```
        if (mat[a][b]) {
```

```
            st.push(b);
```

```
        }
```

```
        else {
```

```
            st.push(a);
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
    // potential candidate of celebrity
```

```
    int c = st.top();
```

```
    st.pop();
```

```
​
```

```
    // Check if c is actually
```

```
    // a celebrity or not
```

```
    for (int i = 0; i < n; i++) {
```

```
        if(i == c) continue;
```

```
​
```

```
        // if any person doesn't
```

```
        // know 'c' or 'c' doesn't
```

```
        // know any person, return -1
```

```
        if (mat[c][i] || !mat[i][c])
```

```
            return -1;
```

```
    }
```

```
​
```

```
    return c;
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
    vector<vector<int> > mat = {{ 1, 1, 0 },
```

```
                                { 0, 1, 0 },
```

```
                                { 0, 1, 1 }};
```

```
    cout << celebrity(mat);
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
1
```

### \[Expected Approach\] Using Two Pointers - O(n) Time and O(1) Space

> The idea is to use [two pointers](https://www.geeksforgeeks.org/dsa/two-pointers-technique/), one from start and one from the end. Assume the start person is A, and the end person is B. If A knows B, then A must not be the celebrity. Else, B must not be the celebrity. At the end of the loop, only one index will be left as a celebrity. Go through each person again and check whether this is the celebrity.

**Step by Step Implementation:**

- Create two indices i and j, where i = 0 and j = n-1
- Run a loop until i is less than j.
- Check if i knows j, then i can't be a celebrity. so increment i, i.e. i++
- Else j cannot be a celebrity, so decrement j, i.e. j--
- Assign i as the celebrity candidate
- Now at last check whether the candidate is actually a celebrity by re-running a loop from 0 to n-1  and constantly checking if the candidate knows a person or if there is a candidate who does not know the candidate. Then we should return -1. else at the end of the loop, we can be sure that the candidate is actually a celebrity.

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
int celebrity(vector<vector<int>> & mat) {
```

```
    int n = mat.size();
```

```
​
```

```
    int i = 0, j = n - 1;
```

```
    while (i < j) {
```

```

```

```
        // j knows i, thus j can't be celebrity
```

```
        if (mat[j][i] == 1)
```

```
            j--;
```

```
​
```

```
        // else i can't be celebrity
```

```
        else
```

```
            i++;
```

```
    }
```

```
​
```

```
    // i points to our celebrity candidate
```

```
    int c = i;
```

```
​
```

```
    // check if c is actually
```

```
    // a celebrity or not
```

```
    for (i = 0; i < n; i++) {
```

```
        if(i == c) continue;
```

```
​
```

```
        // if any person doesn't
```

```
        // know 'c' or 'c' doesn't
```

```
        // know any person, return -1
```

```
        if (mat[c][i] || !mat[i][c])
```

```
            return -1;
```

```
    }
```

```
​
```

```
    return c;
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
    vector<vector<int> > mat = {{ 1, 1, 0 },
```

```
                                { 0, 1, 0 },
```

```
                                { 0, 1, 1 }};
```

```
    cout << celebrity(mat);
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
1
```

Comment


More info

[K](https://www.geeksforgeeks.org/user/kartik/)

[kartik](https://www.geeksforgeeks.org/user/kartik/)

Follow

278

Improve

Article Tags :

- [Stack](https://www.geeksforgeeks.org/category/dsa/data-structures/stack/)
- [Matrix](https://www.geeksforgeeks.org/category/dsa/data-structures/matrix/)
- [DSA](https://www.geeksforgeeks.org/category/dsa/)
- [Microsoft](https://www.geeksforgeeks.org/tag/microsoft/)
- [Amazon](https://www.geeksforgeeks.org/tag/amazon/)
- [Google](https://www.geeksforgeeks.org/tag/google/)
- [Flipkart](https://www.geeksforgeeks.org/tag/flipkart/)
- [Fab.com](https://www.geeksforgeeks.org/tag/fab-com/)
- [Zoho](https://www.geeksforgeeks.org/tag/zoho/)
- [United Health Group](https://www.geeksforgeeks.org/tag/united-health-group/)

+6 More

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

Like278

![Lightbox](https://www.geeksforgeeks.org/dsa/the-celebrity-problem/)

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

reCAPTCHA