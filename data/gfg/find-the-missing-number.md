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

[Open In App](https://geeksforgeeksapp.page.link/?link=https://www.geeksforgeeks.org/find-the-missing-number/?type%3Darticle%26id%3D580&apn=free.programming.programming&isi=1641848816&ibi=org.geeksforgeeks.GeeksforGeeksDev&efr=1)

# Find the Missing Number

Last Updated : 19 Apr, 2025

Comments

Improve

Suggest changes

407 Likes

Like

Report

Given an array **arr\[\]** of size **n-1** with **distinct** integers in the range of **\[1, n\].** This array represents a permutation of the integers from 1 to n with one element missing. Find the missing element in the array.

**Examples:**

> **Input:** arr\[\] = \[8, 2, 4, 5, 3, 7, 1\]
>
> **Output:** 6
>
> **Explanation:** All the numbers from 1 to 8 are present except 6.
>
> **Input:** arr\[\] = \[1, 2, 3, 5\]
>
> **Output:** 4
>
> **Explanation:** Here the size of the array is 4, so the range will be \[1, 5\]. The missing number between 1 to 5 is 4

[Try it on GfG Practice \\
\\
![redirect icon](https://media.geeksforgeeks.org/auth-dashboard-uploads/Group-arrow.svg)](https://www.geeksforgeeks.org/problems/missing-number-in-array1416/1)

Table of Content

- [\[Naive Approach\] Linear Search for Missing Number - O(n^2) Time and O(1) Space](https://www.geeksforgeeks.org/dsa/find-the-missing-number/#naive-approach-on2-time-and-o1-space)
- [\[Better Approach\] Using Hashing - O(n) Time and O(n) Space](https://www.geeksforgeeks.org/dsa/find-the-missing-number/#approach-1-usinghashing-on-time-and-on-space)
- [\[Expected Approach 1\] Using Sum of n terms Formula - O(n) Time and O(1) Space](https://www.geeksforgeeks.org/dsa/find-the-missing-number/#approach-1-using-summation-formula)
- [\[Expected Approach 2\] Using XOR Operation - O(n) Time and O(1) Space](https://www.geeksforgeeks.org/dsa/find-the-missing-number/#approach-3-using-xor-operation-on-time-and-o1-space)

### \[Naive Approach\] Linear Search for Missing Number - O(n^2) Time and O(1) Space

> This approach iterates through each number from 1 to `n` (where `n ` is the size of the array + 1) and checks if the number is present in the array. For each number, it uses a nested loop to search the array. If a number is not found, it is returned as the missing number.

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
int missingNum(vector<int>& arr) {
```

```
    int n = arr.size() + 1;
```

```
​
```

```
    // Iterate from 1 to n and check
```

```
    // if the current number is present
```

```
    for (int i = 1; i <= n; i++) {
```

```
        bool found = false;
```

```
        for (int j = 0; j < n - 1; j++) {
```

```
            if (arr[j] == i) {
```

```
                found = true;
```

```
                break;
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
        // If the current number is not present
```

```
        if (!found)
```

```
            return i;
```

```
    }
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
    vector<int> arr = {8, 2, 4, 5, 3, 7, 1};
```

```
    cout << missingNum(arr) << endl;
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
6

```

### **\[Better Approach\] Using Hashing - O(n) Time and O(n) Space**

> This approach uses a hash array (or frequency array) to track the presence of each number from 1 to `n` in the input array. It first initializes a hash array to store the frequency of each element. Then, it iterates through the hash array to find the number that is missing (i.e., the one with a frequency of 0).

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
int missingNum(vector<int> &arr) {
```

```
​
```

```
    int n = arr.size() + 1;
```

```
​
```

```
    // Create hash array of size n+1
```

```
    vector<int> hash(n + 1, 0);
```

```
​
```

```
    // Store frequencies of elements
```

```
    for (int i = 0; i < n - 1; i++) {
```

```
        hash[arr[i]]++;
```

```
    }
```

```
​
```

```
    // Find the missing number
```

```
    for (int i = 1; i <= n; i++) {
```

```
        if (hash[i] == 0) {
```

```
            return i;
```

```
        }
```

```
    }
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
    vector<int> arr = {8, 2, 4, 5, 3, 7, 1};
```

```
    int res = missingNum(arr);
```

```
    cout << res << endl;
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
6

```

### \[Expected Approach 1\] Using Sum of n terms Formula - O(n) Time and O(1) Space

> The sum of the first **`n`** natural numbers is given by the formula ( **n** **` * (n + 1)) / 2`** **.** The idea is to compute this sum and **subtract** the **sum** of all **elements** in the array from it to get the missing number.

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
int missingNum(vector<int> &arr) {
```

```
    int n = arr.size() + 1;
```

```

```

```
    // Calculate the sum of array elements
```

```
    int sum = 0;
```

```
    for (int i = 0; i < n - 1; i++) {
```

```
        sum += arr[i];
```

```
    }
```

```
​
```

```
    // Calculate the expected sum
```

```
    long long expSum = (n *1LL* (n + 1)) / 2;
```

```
​
```

```
    // Return the missing number
```

```
    return expSum - sum;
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
    vector<int> arr = {8, 2, 4, 5, 3, 7, 1};
```

```
    cout << missingNum(arr);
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
6
```

### \[Expected Approach 2\] Using XOR Operation - O(n) Time and O(1) Space

> **XOR** of a number with itself is **0** i.e. **x ^ x = 0** and the given array **arr\[\]** has numbers in range **\[1, n\]**. This means that the result of **XOR** of first **n** natural numbers with the **XOR** of **all** the **array** elements will be the **missing** number. To do so, calculate XOR of first n natural numbers and XOR of all the array arr\[\] elements, and then our result will be the XOR of both the resultant values.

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
int missingNum(vector<int>& arr) {
```

```
    int n = arr.size() + 1;
```

```
    int xor1 = 0, xor2 = 0;
```

```
​
```

```
    // XOR all array elements
```

```
    for (int i = 0; i < n - 1; i++) {
```

```
        xor2 ^= arr[i];
```

```
    }
```

```
​
```

```
    // XOR all numbers from 1 to n
```

```
    for (int i = 1; i <= n; i++) {
```

```
        xor1 ^= i;
```

```
    }
```

```
​
```

```
    // Missing number is the XOR of xor1 and xor2
```

```
    return xor1 ^ xor2;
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
    vector<int> arr = {8, 2, 4, 5, 3, 7, 1};
```

```
    int res = missingNum(arr);
```

```
    cout << res << endl;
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
6

```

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

HLS playlist request error at URL: https://videos.geeksforgeeks.org/hls/b408151e6131ae7fc588b6bbbf1f10b9gfg-Missingnumberinarray20220412114714.m3u8.

Beginning of dialog window. Escape will cancel and close the window.

TextColorWhiteBlackRedGreenBlueYellowMagentaCyanTransparencyOpaqueSemi-TransparentBackgroundColorBlackWhiteRedGreenBlueYellowMagentaCyanTransparencyOpaqueSemi-TransparentTransparentWindowColorBlackWhiteRedGreenBlueYellowMagentaCyanTransparencyTransparentSemi-TransparentOpaque

Font Size50%75%100%125%150%175%200%300%400%Text Edge StyleNoneRaisedDepressedUniformDropshadowFont FamilyProportional Sans-SerifMonospace Sans-SerifProportional SerifMonospace SerifCasualScriptSmall Caps

Reset restore all settings to the default valuesDone

Close Modal Dialog

End of dialog window.

Missing number in array \| SDE Sheet \| Arrays

Comment


More info

[K](https://www.geeksforgeeks.org/user/kartik/)

[kartik](https://www.geeksforgeeks.org/user/kartik/)

Follow

407

Improve

Article Tags :

- [Searching](https://www.geeksforgeeks.org/category/dsa/algorithm/searching/)
- [DSA](https://www.geeksforgeeks.org/category/dsa/)
- [Arrays](https://www.geeksforgeeks.org/category/dsa/data-structures/c-arrays/)
- [Microsoft](https://www.geeksforgeeks.org/tag/microsoft/)
- [Amazon](https://www.geeksforgeeks.org/tag/amazon/)
- [Morgan Stanley](https://www.geeksforgeeks.org/tag/morgan-stanley/)
- [Qualcomm](https://www.geeksforgeeks.org/tag/qualcomm/)
- [Samsung](https://www.geeksforgeeks.org/tag/samsung/)
- [Cisco](https://www.geeksforgeeks.org/tag/cisco/)
- [Accolite](https://www.geeksforgeeks.org/tag/accolite/)
- [Payu](https://www.geeksforgeeks.org/tag/payu/)
- [Visa](https://www.geeksforgeeks.org/tag/visa/)
- [Ola Cabs](https://www.geeksforgeeks.org/tag/ola-cabs/)
- [Bitwise-XOR](https://www.geeksforgeeks.org/tag/xor/)
- [limited-range-elements](https://www.geeksforgeeks.org/tag/limited-range-elements/)

+11 More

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

Like407

![Lightbox](https://www.geeksforgeeks.org/dsa/find-the-missing-number/)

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