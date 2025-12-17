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

[Open In App](https://geeksforgeeksapp.page.link/?link=https://www.geeksforgeeks.org/quick-sort-algorithm/?type%3Darticle%26id%3D142309&apn=free.programming.programming&isi=1641848816&ibi=org.geeksforgeeks.GeeksforGeeksDev&efr=1)

# Quick Sort

Last Updated : 08 Aug, 2025

Comments

Improve

Suggest changes

873 Likes

Like

Report

**QuickSort** is a sorting algorithm based on the Divide and Conquer that picks an element as a pivot and partitions the given array around the picked pivot by placing the pivot in its correct position in the sorted array.

It works on the principle of **divide and conquer**, breaking down the problem into smaller sub-problems.

There are mainly three steps in the algorithm:

1. **Choose a Pivot:** Select an element from the array as the pivot. The choice of pivot can vary (e.g., first element, last element, random element, or median).
2. **Partition the Array:** Re arrange the array around the pivot. After partitioning, all elements smaller than the pivot will be on its left, and all elements greater than the pivot will be on its right. The pivot is then in its correct position, and we obtain the index of the pivot.
3. **Recursively Call:** Recursively apply the same process to the two partitioned sub-arrays (left and right of the pivot).
4. **Base Case:** The recursion stops when there is only one element left in the sub-array, as a single element is already sorted.

Here’s a basic overview of how the QuickSort algorithm works.

![Heap-Sort-Recursive-Illustration](https://media.geeksforgeeks.org/wp-content/uploads/20240926172924/Heap-Sort-Recursive-Illustration.webp)

### Choice of Pivot

There are many different choices for picking pivots.

- [Always pick the first (or last) element as a pivot](https://www.geeksforgeeks.org/dsa/implement-quicksort-with-first-element-as-pivot/). The below implementation picks the last element as pivot. The problem with this approach is it ends up in the worst case when array is already sorted.
- [Pick a random element as a pivot](https://www.geeksforgeeks.org/dsa/quicksort-using-random-pivoting/). This is a preferred approach because it does not have a pattern for which the worst case happens.
- Pick the median element is pivot. This is an ideal approach in terms of time complexity as [we can find median in linear time](https://www.geeksforgeeks.org/dsa/median-of-an-unsorted-array-in-liner-time-on/) and the partition function will always divide the input array into two halves. But it takes more time on average as median finding has high constants.

### Partition Algorithm

The key process in **quickSort** is a **partition().** There are three common algorithms to partition. All these algorithms have O(n) time complexity.

1. [**Naive Partition**](https://www.geeksforgeeks.org/dsa/naive-partition-algorithm/): Here we create copy of the array. First put all smaller elements and then all greater. Finally we copy the temporary array back to original array. This requires O(n) extra space.
2. [**Lomuto Partition**](https://www.geeksforgeeks.org/dsa/lomuto-partition-algorithm/): We have used this partition in this article. This is a simple algorithm, we keep track of index of smaller elements and keep swapping. We have used it here in this article because of its simplicity.
3. [**Hoare's Partition**](https://www.geeksforgeeks.org/dsa/hoare-s-partition-algorithm/): This is the fastest of all. Here we traverse array from both sides and keep swapping greater element on left with smaller on right while the array is not partitioned. Please refer [Hoare’s vs Lomuto](https://www.geeksforgeeks.org/hoares-vs-lomuto-partition-scheme-quicksort/) for details.

### Working of Lomuto Partition Algorithm with Illustration

> The logic is simple, we start from the leftmost element and keep track of the index of smaller (or equal) elements as **i**. While traversing, if we find a smaller element, we swap the current element with **arr\[i\]**. Otherwise, we ignore the current element.

[Try it on GfG Practice \\
\\
![redirect icon](https://media.geeksforgeeks.org/auth-dashboard-uploads/Group-arrow.svg)](https://www.geeksforgeeks.org/problems/quick-sort/1)

Let us understand the working of partition algorithm with the help of the following example:

![quick-sort-1.webp](https://media.geeksforgeeks.org/wp-content/uploads/20241111171208918304/quick-sort-1.webp)![quick-sort-1.webp](https://media.geeksforgeeks.org/wp-content/uploads/20241111171208918304/quick-sort-1.webp)

![quick-sort-2.webp](https://media.geeksforgeeks.org/wp-content/uploads/20241111171208918304/quick-sort-1.webp)![quick-sort-2.webp](https://media.geeksforgeeks.org/wp-content/uploads/20241111171208918304/quick-sort-1.webp)

![quick-sort-3-1.png](https://media.geeksforgeeks.org/wp-content/uploads/20241111171208918304/quick-sort-1.webp)![quick-sort-3-1.png](https://media.geeksforgeeks.org/wp-content/uploads/20241111171208918304/quick-sort-1.webp)

![quick-sort-4.webp](https://media.geeksforgeeks.org/wp-content/uploads/20241111171208918304/quick-sort-1.webp)![quick-sort-4.webp](https://media.geeksforgeeks.org/wp-content/uploads/20241111171208918304/quick-sort-1.webp)

![quick-sort.png](https://media.geeksforgeeks.org/wp-content/uploads/20241111171208918304/quick-sort-1.webp)![quick-sort.png](https://media.geeksforgeeks.org/wp-content/uploads/20241111171208918304/quick-sort-1.webp)

![quick-sort-6.webp](https://media.geeksforgeeks.org/wp-content/uploads/20241111171208918304/quick-sort-1.webp)![quick-sort-6.webp](https://media.geeksforgeeks.org/wp-content/uploads/20241111171208918304/quick-sort-1.webp)

PreviousPlayNext1 / 6

### Illustration of QuickSort Algorithm

In the previous step, we looked at how the **partitioning** process rearranges the array based on the chosen **pivot**. Next, we apply the same method recursively to the smaller sub-arrays on the **left** and **right** of the pivot. Each time, we select new pivots and partition the arrays again. This process continues until only one element is left, which is always sorted. Once every element is in its correct position, the entire array is sorted.

Below image illustrates, how the recursive method calls for the smaller sub-arrays on the **left** and **right** of the **pivot**:

![quick-sort--images](https://media.geeksforgeeks.org/wp-content/uploads/20240925173636/quick-sort--images.webp)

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
int partition(vector<int>& arr, int low, int high) {
```

```

```

```
    // choose the pivot
```

```
    int pivot = arr[high];
```

```

```

```
    // undex of smaller element and indicates
```

```
    // the right position of pivot found so far
```

```
    int i = low - 1;
```

```
​
```

```
    // Traverse arr[low..high] and move all smaller
```

```
    // elements on left side. Elements from low to
```

```
    // i are smaller after every iteration
```

```
    for (int j = low; j <= high - 1; j++) {
```

```
        if (arr[j] < pivot) {
```

```
            i++;
```

```
            swap(arr[i], arr[j]);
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
    // move pivot after smaller elements and
```

```
    // return its position
```

```
    swap(arr[i + 1], arr[high]);
```

```
    return i + 1;
```

```
}
```

```
​
```

```
// the QuickSort function implementation
```

```
void quickSort(vector<int>& arr, int low, int high) {
```

```

```

```
    if (low < high) {
```

```

```

```
        // pi is the partition return index of pivot
```

```
        int pi = partition(arr, low, high);
```

```
​
```

```
        // recursion calls for smaller elements
```

```
        // and greater or equals elements
```

```
        quickSort(arr, low, pi - 1);
```

```
        quickSort(arr, pi + 1, high);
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
int main() {
```

```
    vector<int> arr = {10, 7, 8, 9, 1, 5};
```

```
    int n = arr.size();
```

```
    quickSort(arr, 0, n - 1);
```

```

```

```
    for (int i = 0; i < n; i++) {
```

```
        cout << arr[i] << " ";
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

CJavaPythonC#JavaScript

**Output**

```
1 5 7 8 9 10
```

### Complexity Analysis of Quick Sort

**Time Complexity:**

- **Best Case:**(Ω(n log n)), Occurs when the pivot element divides the array into two equal halves.
- **Average Case**(θ(n log n)), On average, the pivot divides the array into two parts, but not necessarily equal.
- **Worst Case:**(O(n²)), Occurs when the smallest or largest element is always chosen as the pivot (e.g., sorted arrays).

**Auxiliary Space:**

- **Worst-case scenario:** **O(n)** due to unbalanced partitioning leading to a skewed recursion tree requiring a call stack of size O(n).
- **Best-case scenario: O(log n)** as a result of balanced partitioning leading to a balanced recursion tree with a call stack of size O(log n).

Please refer [Time and Space Complexity Analysis of Quick Sort](https://www.geeksforgeeks.org/time-and-space-complexity-analysis-of-quick-sort/) for more details.

### Advantages of Quick Sort

- It is a divide-and-conquer algorithm that makes it easier to solve problems.
- It is efficient on large data sets.
- It has a low overhead, as it only requires a small amount of memory to function.
- It is Cache Friendly as we work on the same array to sort and do not copy data to any auxiliary array.
- Fastest general purpose algorithm for large data when stability is not required.
- It is [**tail recursive**](https://www.geeksforgeeks.org/tail-recursion/) and hence all the [tail call optimization](https://www.geeksforgeeks.org/quicksort-tail-call-optimization-reducing-worst-case-space-log-n/) can be done.

### Disadvantages of Quick Sort

- It has a worst-case time complexity of O(n2), which occurs when the pivot is chosen poorly.
- It is not a good choice for small data sets.
- It is not a stable sort, meaning that if two elements have the same key, their relative order will not be preserved in the sorted output in case of quick sort, because here we are swapping elements according to the pivot's position (without considering their original positions).

### Applications of Quick Sort

- Sorting large datasets efficiently in memory.
- Used in library sort functions (like C++ std::sort and Java Arrays.sort for primitives).
- Arranging records in databases for faster searching.
- Preprocessing step in algorithms requiring sorted input (e.g., binary search, two-pointer techniques).
- Finding the kth smallest/largest element using Quickselect (a variant of quicksort).
- Sorting arrays of objects based on multiple keys (custom comparators).
- Data compression algorithms (like Huffman coding preprocessing).
- Graphics and computational geometry (e.g., convex hull algorithms).

Please refer [Application of Quicksort](https://www.geeksforgeeks.org/application-and-uses-of-quicksort/) for more details.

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

HLS playlist request error at URL: https://videos.geeksforgeeks.org/5c668a30a0c3e8e888afbd3a6ee60cacgfg-QuickSortIntroduction20241008115157/video.m3u8.

Beginning of dialog window. Escape will cancel and close the window.

TextColorWhiteBlackRedGreenBlueYellowMagentaCyanTransparencyOpaqueSemi-TransparentBackgroundColorBlackWhiteRedGreenBlueYellowMagentaCyanTransparencyOpaqueSemi-TransparentTransparentWindowColorBlackWhiteRedGreenBlueYellowMagentaCyanTransparencyTransparentSemi-TransparentOpaque

Font Size50%75%100%125%150%175%200%300%400%Text Edge StyleNoneRaisedDepressedUniformDropshadowFont FamilyProportional Sans-SerifMonospace Sans-SerifProportional SerifMonospace SerifCasualScriptSmall Caps

Reset restore all settings to the default valuesDone

Close Modal Dialog

End of dialog window.

QuickSort Introduction

![Video Thumbnail](https://media.geeksforgeeks.org/geeksforgeeks/QuickSortIntroduction/QuickSortIntroduction20241008115150-small.png)

## QuickSort Introduction

![Video Thumbnail](https://media.geeksforgeeks.org/geeksforgeeks/QuickSortusingLomutoPartition/QuickSortusingLomutoPartition20241008115629-small.png)

## QuickSort using Lomuto Partition

Comment


More info

[K](https://www.geeksforgeeks.org/user/kartik/)

[kartik](https://www.geeksforgeeks.org/user/kartik/)

Follow

873

Improve

Article Tags :

- [Divide and Conquer](https://www.geeksforgeeks.org/category/dsa/algorithm/divide-and-conquer/)
- [Sorting](https://www.geeksforgeeks.org/category/dsa/algorithm/sorting/)
- [DSA](https://www.geeksforgeeks.org/category/dsa/)
- [Adobe](https://www.geeksforgeeks.org/tag/adobe/)
- [Qualcomm](https://www.geeksforgeeks.org/tag/qualcomm/)
- [Samsung](https://www.geeksforgeeks.org/tag/samsung/)
- [Goldman Sachs](https://www.geeksforgeeks.org/tag/goldman-sachs/)
- [SAP Labs](https://www.geeksforgeeks.org/tag/sap-labs/)
- [Target Corporation](https://www.geeksforgeeks.org/tag/target-corporation/)
- [HSBC](https://www.geeksforgeeks.org/tag/hsbc/)
- [Quick Sort](https://www.geeksforgeeks.org/tag/quick-sort/)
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

Like873

![Lightbox](https://www.geeksforgeeks.org/dsa/quick-sort-algorithm/)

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