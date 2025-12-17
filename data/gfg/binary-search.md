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

[Open In App](https://geeksforgeeksapp.page.link/?link=https://www.geeksforgeeks.org/binary-search/?type%3Darticle%26id%3D142311&apn=free.programming.programming&isi=1641848816&ibi=org.geeksforgeeks.GeeksforGeeksDev&efr=1)

# Binary Search

Last Updated : 10 Sep, 2025

Comments

Improve

Suggest changes

1.13k Likes

Like

Report

**Binary Search** is a [searching algorithm](https://www.geeksforgeeks.org/dsa/searching-algorithms/) that operates on a sorted or monotonic search space, repeatedly dividing it into halves to find a target value or optimal answer in logarithmic time O(log N).

![binnary-search-](https://media.geeksforgeeks.org/wp-content/uploads/20240506155201/binnary-search-.webp)Binary Search Algorithm

### Conditions to apply Binary Search Algorithm in a Data Structure

To apply Binary Search algorithm:

- The data structure must be sorted.
- Access to any element of the data structure should take constant time.

### Binary Search Algorithm

Below is the step-by-step algorithm for Binary Search:

- Divide the search space into two halves by **finding the middle index "mid"**.
- Compare the middle element of the search space with the **key**.
- If the **key** is found at middle element, the process is terminated.
- If the **key** is not found at middle element, choose which half will be used as the next search space.

  -\> If the **key** is smaller than the middle element, then the **left** side is used for next search.

  -\> If the **key** is larger than the middle element, then the **right** side is used for next search.
- This process is continued until the **key** is found or the total search space is exhausted.

### How does Binary Search Algorithm work?

To understand the working of binary search, consider the following illustration:

Consider an array **arr\[\] = {2, 5, 8, 12, 16, 23, 38, 56, 72, 91}**, and the **target = 23**.

![Binary-Search-1.webp](https://media.geeksforgeeks.org/wp-content/uploads/20250219155359690903/Binary-Search-1.webp)![Binary-Search-1.webp](https://media.geeksforgeeks.org/wp-content/uploads/20250219155359690903/Binary-Search-1.webp)

![Binary-Search-2.webp](https://media.geeksforgeeks.org/wp-content/uploads/20250219155359020153/Binary-Search-2.webp)![Binary-Search-2.webp](https://media.geeksforgeeks.org/wp-content/uploads/20250219155359020153/Binary-Search-2.webp)

![Binary-Search-3.webp](https://media.geeksforgeeks.org/wp-content/uploads/20250219155358414164/Binary-Search-3.webp)![Binary-Search-3.webp](https://media.geeksforgeeks.org/wp-content/uploads/20250219155358414164/Binary-Search-3.webp)

![Binary-Search-4.png](https://media.geeksforgeeks.org/wp-content/uploads/20250219155357890968/Binary-Search-4.png)![Binary-Search-4.png](https://media.geeksforgeeks.org/wp-content/uploads/20250219155357890968/Binary-Search-4.png)

PreviousPauseNext1 / 4

### How to Implement Binary Search Algorithm?

The **Binary Search Algorithm** can be implemented in the following two ways

- Iterative Binary Search Algorithm
- Recursive Binary Search Algorithm

### **Iterative Binary Search Algorithm: O(log n) Time and O(1) Space**

> Here we use a while loop to continue the process of comparing the key and splitting the search space in two halves.

[Try it on GfG Practice \\
\\
![redirect icon](https://media.geeksforgeeks.org/auth-dashboard-uploads/Group-arrow.svg)](https://www.geeksforgeeks.org/problems/binary-search-1587115620/1)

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
int binarySearch(vector<int> &arr, int x) {
```

```
    int low = 0;
```

```
    int high = arr.size() - 1;
```

```
    while (low <= high) {
```

```
        int mid = low + (high - low) / 2;
```

```
​
```

```
        // Check if x is present at mid
```

```
        if (arr[mid] == x)
```

```
            return mid;
```

```
​
```

```
        // If x greater, ignore left half
```

```
        if (arr[mid] < x)
```

```
            low = mid + 1;
```

```
​
```

```
        // If x is smaller, ignore right half
```

```
        else
```

```
            high = mid - 1;
```

```
    }
```

```
​
```

```
    // If we reach here, then element was not present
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
    vector<int> arr = { 2, 3, 4, 10, 40 };
```

```
    int x = 10;
```

```
    int result = binarySearch(arr, x);
```

```
    if(result == -1) cout << "Element is not present in array";
```

```
    else cout << "Element is present at index " << result;
```

```
    return 0;
```

```
}
```

CJavaPythonC#JavaScriptPHP

**Output**

```
Element is present at index 3
```

### **Recursive Binary Search Algorithm:**

> Create a recursive function and compare the mid of the search space with the key. And based on the result either return the index where the key is found or call the recursive function for the next search space.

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
// A recursive binary search function. It returns
```

```
// location of x in given array arr[low..high] is present,
```

```
// otherwise -1
```

```
int binarySearch(vector<int> &arr, int low, int high, int x) {
```

```
    if (high >= low) {
```

```
        int mid = low + (high - low) / 2;
```

```
​
```

```
        // If the element is present at the middle
```

```
        // itself
```

```
        if (arr[mid] == x)
```

```
            return mid;
```

```
​
```

```
        // If element is smaller than mid, then
```

```
        // it can only be present in left subarray
```

```
        if (arr[mid] > x)
```

```
            return binarySearch(arr, low, mid - 1, x);
```

```
​
```

```
        // Else the element can only be present
```

```
        // in right subarray
```

```
        return binarySearch(arr, mid + 1, high, x);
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
    vector<int> arr = { 2, 3, 4, 10, 40 };
```

```
    int query = 10;
```

```
    int n = arr.size();
```

```
    int result = binarySearch(arr, 0, n - 1, query);
```

```
    if (result == -1) cout << "Element is not present in array";
```

```
    else cout << "Element is present at index " << result;
```

```
    return 0;
```

```
}
```

CJavaPythonC#JavaScriptPHP

**Output**

```
Element is present at index 3
```

### Complexity Analysis of Binary Search Algorithm

- **Time Complexity:**

  -\> Best Case: O(1)

  -\> Average Case: O(log N)

  -\> Worst Case: O(log N)
- **Auxiliary Space:** O(1), If the recursive call stack is considered then the auxiliary space will be O(log N).

Please refer [Time and Space Complexity Analysis of Binary Search](https://www.geeksforgeeks.org/dsa/complexity-analysis-of-binary-search/) for more details.

### Binary Search Visualizer

Visualization of Binary Search

# Visualization of Binary Search

2

5

8

12

16

23

38

56

72

91

Start Search

Iterations: 0

### **Applications of Binary Search Algorithm**

- Searching in sorted arrays
- Finding first/last occurrence or closest match in a sorted array
- Database indexing — Used in B-trees and similar structures for fast data lookup.
- Debugging in version control — Tools like `git bisect` use binary search to isolate faulty commits.
- Network routing & IP lookup — Efficiently find routing entries in tables sorted by address ranges.
- File systems & libraries — Fast search through sorted directories or symbol tables.
- Gaming/graphics — Collision detection or ray tracing using sorted spatial data.
- Machine learning tuning — Efficient hyperparameter search (e.g., learning rate, thresholds).
- Optimization problems & competitive programming — Solve boundary-value challenges by narrowing search space.
- Advanced data structures — Binary search trees, self-balancing BSTs, and fractional cascading rely on search logic.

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

HLS playlist request error at URL: https://videos.geeksforgeeks.org/hls/ee15fc44db518b9a50c33273086becdegfg-BinarySearchinPython202302171321532024051717455820240709125104.m3u8.

Beginning of dialog window. Escape will cancel and close the window.

TextColorWhiteBlackRedGreenBlueYellowMagentaCyanTransparencyOpaqueSemi-TransparentBackgroundColorBlackWhiteRedGreenBlueYellowMagentaCyanTransparencyOpaqueSemi-TransparentTransparentWindowColorBlackWhiteRedGreenBlueYellowMagentaCyanTransparencyTransparentSemi-TransparentOpaque

Font Size50%75%100%125%150%175%200%300%400%Text Edge StyleNoneRaisedDepressedUniformDropshadowFont FamilyProportional Sans-SerifMonospace Sans-SerifProportional SerifMonospace SerifCasualScriptSmall Caps

Reset restore all settings to the default valuesDone

Close Modal Dialog

End of dialog window.

Iterative Binary Search Tree

### Problems Based on Binary Search

- [Square Root of Integer](https://www.geeksforgeeks.org/dsa/square-root-of-an-integer/)
- [First and Last Positions in a sorted array](https://www.geeksforgeeks.org/dsa/find-first-and-last-positions-of-an-element-in-a-sorted-array/)
- [Count 1’s in a sorted binary array](https://www.geeksforgeeks.org/dsa/count-1s-sorted-binary-array/)
- [Unbounded Binary Search](https://www.geeksforgeeks.org/dsa/find-the-point-where-a-function-becomes-negative/)
- [Minimum in a sorted rotated array](https://www.geeksforgeeks.org/dsa/find-minimum-element-in-a-sorted-and-rotated-array/)
- [Search in a sorted rotated array](https://www.geeksforgeeks.org/dsa/search-an-element-in-a-sorted-and-pivoted-array/)
- [Aggressive Cows](https://www.geeksforgeeks.org/dsa/assign-stalls-to-k-cows-to-maximize-the-minimum-distance-between-them/)

### **Related Links**

- [Top Binary Search Interview Questions](https://www.geeksforgeeks.org/dsa/top-50-binary-search-tree-coding-problems-for-interviews/)
- [Searching Coding Practice](https://www.geeksforgeeks.org/explore?page=2&category=Searching&sortBy=submissions)

Comment


More info

[K](https://www.geeksforgeeks.org/user/kartik/)

[kartik](https://www.geeksforgeeks.org/user/kartik/)

Follow

1.13k

Improve

Article Tags :

- [Divide and Conquer](https://www.geeksforgeeks.org/category/dsa/algorithm/divide-and-conquer/)
- [Searching](https://www.geeksforgeeks.org/category/dsa/algorithm/searching/)
- [DSA](https://www.geeksforgeeks.org/category/dsa/)
- [Oracle](https://www.geeksforgeeks.org/tag/oracle/)
- [Qualcomm](https://www.geeksforgeeks.org/tag/qualcomm/)
- [SAP Labs](https://www.geeksforgeeks.org/tag/sap-labs/)
- [Binary Search](https://www.geeksforgeeks.org/tag/binary-search/)
- [Infosys](https://www.geeksforgeeks.org/tag/infosys/)
- [TCS](https://www.geeksforgeeks.org/tag/tcs/)
- [Wipro](https://www.geeksforgeeks.org/tag/wipro/)
- [Accenture](https://www.geeksforgeeks.org/tag/accenture/)
- [DSA Tutorials](https://www.geeksforgeeks.org/tag/dsa-tutorials/)

+8 More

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

Like1.13k

![Lightbox](https://www.geeksforgeeks.org/dsa/binary-search/)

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