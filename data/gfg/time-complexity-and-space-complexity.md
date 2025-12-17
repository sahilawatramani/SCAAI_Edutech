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

[Open In App](https://geeksforgeeksapp.page.link/?link=https://www.geeksforgeeks.org/time-complexity-and-space-complexity/?type%3Darticle%26id%3D589449&apn=free.programming.programming&isi=1641848816&ibi=org.geeksforgeeks.GeeksforGeeksDev&efr=1)

# Time and Space Complexity

Last Updated : 31 Jul, 2025

Comments

Improve

Suggest changes

279 Likes

Like

Report

Many times there are more than one ways to solve a problem with different algorithms and we need a way to compare multiple ways. Also, there are situations where we would like to know how much time and resources an algorithm might take when implemented. To measure performance of algorithms, we typically use time and space complexity analysis. The idea is to measure [order of growths](https://www.geeksforgeeks.org/gate/order-o-f-growth/) in terms of input size.

- Independent of the machine and its configuration, on which the algorithm is running on.
- Shows a direct correlation with the number of inputs.
- Can distinguish two algorithms clearly without ambiguity.

**Time Complexity:** The time complexity of an algorithm quantifies the amount of time taken by an algorithm to run as a function of the length of the input. Note that the time to run is a function of the length of the input and not the actual execution time of the machine on which the algorithm is running on.

The valid algorithm takes a finite amount of time for execution. The time required by the algorithm to solve given problem is called _**time complexity**_ of the algorithm. Time complexity is very useful measure in algorithm analysis.

It is the time needed for the completion of an algorithm. To estimate the time complexity, we need to consider the cost of each fundamental instruction and the number of times the instruction is executed.

Example 1: Addition of two scalar variables.

```
Algorithm ADD SCALAR(A, B)
//Description: Perform arithmetic addition of two numbers
//Input: Two scalar variables A and B
//Output: variable C, which holds the addition of A and B
C <- A + B
return C
```

The addition of two scalar numbers requires one addition operation. the time complexity of this algorithm is constant, so T(n) = O(1) .

In order to calculate time complexity on an algorithm, it is assumed that a **constant time c** is taken to execute one operation, and then the total operations for an input length on **N** are calculated. Consider an example to understand the process of calculation: Suppose a problem is to [find whether a pair **(X, Y)** exists in an array, A of **N** elements whose sum is **Z**](https://www.geeksforgeeks.org/dsa/check-if-pair-with-given-sum-exists-in-array/). The simplest idea is to consider every pair and check if it satisfies the given condition or not.

The pseudo-code is as follows:

```
int a[n];
for(int i = 0;i < n;i++)
  cin >> a[i]

for(int i = 0;i < n;i++)
  for(int j = 0;j < n;j++)
    if(i!=j && a[i]+a[j] == z)
       return true
return false
```

Below is the implementation of the above approach:

Loading Playground...

C++`
`

```
// C++ program for the above approach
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
// Function to find a pair in the given
```

```
// array whose sum is equal to z
```

```
bool findPair(int a[], int n, int z)
```

```
{
```

```
    // Iterate through all the pairs
```

```
    for (int i = 0; i < n; i++)
```

```
        for (int j = 0; j < n; j++)
```

```
​
```

```
            // Check if the sum of the pair
```

```
            // (a[i], a[j]) is equal to z
```

```
            if (i != j && a[i] + a[j] == z)
```

```
                return true;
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
// Driver Code
```

```
int main()
```

```
{
```

```
    // Given Input
```

```
    int a[] = { 1, -2, 1, 0, 5 };
```

```
    int z = 0;
```

```
    int n = sizeof(a) / sizeof(a[0]);
```

```
​
```

```
    // Function Call
```

```
    if (findPair(a, n, z))
```

```
        cout << "True";
```

```
    else
```

```
        cout << "False";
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
False
```

Assuming that each of the operations in the computer takes approximately constant time, let it be **c**. The number of lines of code executed actually depends on the value of **Z**. During analyses of the algorithm, mostly the worst-case scenario is considered, i.e., when there is no pair of elements with sum equals **Z**. In the worst case,

- **N\*c** operations are required for input.
- The outer loop **i** loop runs **N** times.
- For each **i**, the inner loop **j** loop runs **N** times.

So total execution time is **N\*c + N\*N\*c + c**. Now ignore the lower order terms since the lower order terms are relatively insignificant for large input, therefore only the highest order term is taken (without constant) which is **N\*N** in this case. Different notations are used to describe the limiting behavior of a function, but since the worst case is taken so [big-O notation](https://www.geeksforgeeks.org/dsa/analysis-algorithms-big-o-analysis/) will be used to represent the time complexity.

Hence, the time complexity is **O(N** ****2**** **)** for the above algorithm. Note that the time complexity is solely based on the number of elements in array **A** i.e the input length, so if the length of the array will increase the time of execution will also increase.

**Order of growth** is how the time of execution depends on the length of the input. In the above example, it is clearly evident that the time of execution quadratically depends on the length of the array. Order of growth will help to compute the running time with ease.

**Another Example:** Let's calculate the time complexity of the below algorithm:

Loading Playground...

C++`
count = 0
for (int i = N; i > 0; i /= 2)
for (int j = 0; j < i; j++)
    count++;
`JavaPythonC#JavaScript

This is a tricky case. In the first look, it seems like the complexity is **O(N \* log N)**. **N** for the **j′s** loop and **log(N)** for **i′s** loop. But it's wrong. Let's see why.

Think about how many times **count++** will run.

- When **i = N**, it will run **N** times.
- When **i = N / 2**, it will run **N / 2** times.
- When **i = N / 4**, it will run **N / 4** times.
- And so on.

The total number of times **count++** will run is **N + N/2 + N/4+...+1= 2 \* N**. So the time complexity will be **O(N)**.

Some general time complexities are listed below with the input range for which they are accepted in competitive programming:

| **Input Length** | **Worst Accepted Time Complexity** | **Usually type of solutions** |
| 10 -12 | O(N!) | [Recursion](https://www.geeksforgeeks.org/dsa/introduction-to-recursion-2/) and [backtracking](https://www.geeksforgeeks.org/dsa/backtracking-algorithms/) |
| 15-18 | O(2N \\* N) | Recursion, backtracking, and [bit manipulation](https://www.geeksforgeeks.org/dsa/bits-manipulation-important-tactics/) |
| 18-22 | O(2N \\* N) | Recursion, backtracking, and bit manipulation |
| 30-40 | O(2N/2 \\* N) | [Meet in the middle](https://www.geeksforgeeks.org/dsa/meet-in-the-middle/), [Divide and Conquer](https://www.geeksforgeeks.org/dsa/introduction-to-divide-and-conquer-algorithm/) |
| 100 | O(N4) | [Dynamic programming](https://www.geeksforgeeks.org/competitive-programming/dynamic-programming/), [Constructive](https://www.geeksforgeeks.org/) |
| 400 | O(N3) | Dynamic programming, Constructive |
| 2K | O(N2\\* log N) | Dynamic programming, [Binary Search](https://www.geeksforgeeks.org/dsa/binary-search/), [Sorting](https://www.geeksforgeeks.org/dsa/sorting-algorithms/), <br>Divide and Conquer |
| 10K | O(N2) | Dynamic programming, [Graph](https://www.geeksforgeeks.org/dsa/graph-data-structure-and-algorithms/), [Trees](https://www.geeksforgeeks.org/dsa/binary-tree-data-structure/), Constructive |
| 1M | O(N\* log N) | Sorting, Binary Search, Divide and Conquer |
| 100M | O(N), O(log N), O(1) | Constructive, [Mathematical,](https://www.geeksforgeeks.org/dsa/mathematical-algorithms/) [Greedy Algorithms](https://www.geeksforgeeks.org/dsa/greedy-algorithms-general-structure-and-applications/) |

#### **Space Complexity:**

**Definition -**

Problem-solving using computer requires memory to hold temporary data or final result while the program is in execution. The amount of memory required by the algorithm to solve given problem is called **space complexity** of the algorithm.

The space complexity of an algorithm quantifies the amount of space taken by an algorithm to run as a function of the length of the input. Consider an example: Suppose a problem to find the [frequency of array elements](https://www.geeksforgeeks.org/dsa/counting-frequencies-of-array-elements/).

It is the amount of memory needed for the completion of an algorithm.

To estimate the memory requirement we need to focus on two parts:

**(1) A fixed part:** It is independent of the input size. It includes memory for instructions (code), constants, variables, etc.

**(2) A variable part:** It is dependent on the input size. It includes memory for recursion stack, referenced variables, etc.

**Example : Addition of two scalar variables**

```
Algorithm ADD SCALAR(A, B)
//Description: Perform arithmetic addition of two numbers
//Input: Two scalar variables A and B
//Output: variable C, which holds the addition of A and B
C <— A+B
return C
```

The addition of two scalar numbers requires one extra memory location to hold the result. Thus the space complexity of this algorithm is constant, hence S(n) = O(1).

The pseudo-code is as follows:

```
int freq[n];
int a[n];
for(int i = 0; i<n; i++)
{
   cin>>a[i];
   freq[a[i]]++;
}
```

Below is the implementation of the above approach:

Loading Playground...

C++`
`

```
// C++ program for the above approach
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
// Function to count frequencies of array items
```

```
void countFreq(int arr[], int n)
```

```
{
```

```
    unordered_map<int, int> freq;
```

```
​
```

```
    // Traverse through array elements and
```

```
    // count frequencies
```

```
    for (int i = 0; i < n; i++)
```

```
        freq[arr[i]]++;
```

```
​
```

```
    // Traverse through map and print frequencies
```

```
    for (auto x : freq)
```

```
        cout << x.first << " " << x.second << endl;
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
int main()
```

```
{
```

```
    // Given array
```

```
    int arr[] = { 10, 20, 20, 10, 10, 20, 5, 20 };
```

```
    int n = sizeof(arr) / sizeof(arr[0]);
```

```
​
```

```
    // Function Call
```

```
    countFreq(arr, n);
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
5 1
20 4
10 3

```

Here two arrays of length **N**, and variable **i** are used in the algorithm so, the total space used is **N \* c + N \* c + 1 \* c = 2N \* c + c**, where **c** is a unit space taken. For many inputs, constant **c** is insignificant, and it can be said that the space complexity is **O(N)**.

There is also **auxiliary space,** which is different from space complexity. The main difference is where space complexity quantifies the total space used by the algorithm, auxiliary space quantifies the extra space that is used in the algorithm apart from the given input. In the above example, the auxiliary space is the space used by the freq\[\] array because that is not part of the given input. So total auxiliary space is **N \* c + c** which is **O(N)** only.

Comment


More info

[U](https://www.geeksforgeeks.org/user/UtkarshPandey6/)

[UtkarshPandey6](https://www.geeksforgeeks.org/user/UtkarshPandey6/)

Follow

279

Improve

Article Tags :

- [Analysis of Algorithms](https://www.geeksforgeeks.org/category/dsa/algorithm/analysis/)
- [DSA](https://www.geeksforgeeks.org/category/dsa/)
- [time complexity](https://www.geeksforgeeks.org/tag/time-complexity/)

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

Like279

![Lightbox](https://www.geeksforgeeks.org/dsa/time-complexity-and-space-complexity/)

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