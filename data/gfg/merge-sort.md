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

[Open In App](https://geeksforgeeksapp.page.link/?link=https://www.geeksforgeeks.org/merge-sort/?type%3Darticle%26id%3D142308&apn=free.programming.programming&isi=1641848816&ibi=org.geeksforgeeks.GeeksforGeeksDev&efr=1)

# Merge Sort

Last Updated : 19 Aug, 2025

Comments

Improve

Suggest changes

1.30k Likes

Like

Report

**Merge sort** is a popular sorting algorithm known for its efficiency and stability. It follows the [**divide-and-conquer**](https://www.geeksforgeeks.org/introduction-to-divide-and-conquer-algorithm-data-structure-and-algorithm-tutorials/) approach. It works by recursively dividing the input array into two halves, recursively sorting the two halves and finally merging them back together to obtain the sorted array.

![Merge-Sort-Algorithm-(1)](https://media.geeksforgeeks.org/wp-content/uploads/20230706153706/Merge-Sort-Algorithm-(1).png)

### How does Merge Sort work?

Here's a step-by-step explanation of how merge sort works:

> 1. **Divide:** Divide the list or array recursively into two halves until it can no more be divided.
> 2. **Conquer:** Each subarray is sorted individually using the merge sort algorithm.
> 3. **Merge:** The sorted subarrays are merged back together in sorted order. The process continues until all elements from both subarrays have been merged.

[Try it on GfG Practice \\
\\
![redirect icon](https://media.geeksforgeeks.org/auth-dashboard-uploads/Group-arrow.svg)](https://www.geeksforgeeks.org/problems/merge-sort/1)

### Illustration of Merge Sort:

Let's sort the array or list **\[38, 27, 43, 10\]** using Merge Sort

![Merge-Sort-1.webp](https://media.geeksforgeeks.org/wp-content/uploads/20240627163910/Merge-Sort-1.webp)![Merge-Sort-1.webp](https://media.geeksforgeeks.org/wp-content/uploads/20240627163910/Merge-Sort-1.webp)

![Merge-Sort-2.webp](https://media.geeksforgeeks.org/wp-content/uploads/20240627163910/Merge-Sort-2.webp)![Merge-Sort-2.webp](https://media.geeksforgeeks.org/wp-content/uploads/20240627163910/Merge-Sort-2.webp)

![Merge-Sort-3.webp](https://media.geeksforgeeks.org/wp-content/uploads/20240627163911/Merge-Sort-3.webp)![Merge-Sort-3.webp](https://media.geeksforgeeks.org/wp-content/uploads/20240627163911/Merge-Sort-3.webp)

![Merge-Sort-4.webp](https://media.geeksforgeeks.org/wp-content/uploads/20240627163912/Merge-Sort-4.webp)![Merge-Sort-4.webp](https://media.geeksforgeeks.org/wp-content/uploads/20240627163912/Merge-Sort-4.webp)

PreviousPauseNext1 / 4

> Let's look at the working of above example:
>
> **Divide:**
>
> - **\[38, 27, 43, 10\]** is divided into **\[38, 27** \] and **\[43, 10\]** .
> - **\[38, 27\]** is divided into **\[38\]** and **\[27\]** .
> - **\[43, 10\]** is divided into **\[43\]** and **\[10\]** .
>
> **Conquer:**
>
> - **\[38\]** is already sorted.
> - **\[27\]** is already sorted.
> - **\[43\]** is already sorted.
> - **\[10\]** is already sorted.
>
> **Merge:**
>
> - Merge **\[38\]** and **\[27\]** to get **\[27, 38\]** .
> - Merge **\[43\]** and **\[10\]** to get **\[10,43\]** .
> - Merge **\[27, 38\]** and **\[10,43\]** to get the final sorted list **\[10, 27, 38, 43\]**
>
> Therefore, the sorted list is **\[10, 27, 38, 43\]** .

Loading Playground...

C++`
`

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
// Merges two subarrays of arr[].
```

```
// First subarray is arr[left..mid]
```

```
// Second subarray is arr[mid+1..right]
```

```
void merge(vector<int>& arr, int left,
```

```
                     int mid, int right){
```

```

```

```
    int n1 = mid - left + 1;
```

```
    int n2 = right - mid;
```

```
​
```

```
    // Create temp vectors
```

```
    vector<int> L(n1), R(n2);
```

```
​
```

```
    // Copy data to temp vectors L[] and R[]
```

```
    for (int i = 0; i < n1; i++)
```

```
        L[i] = arr[left + i];
```

```
    for (int j = 0; j < n2; j++)
```

```
        R[j] = arr[mid + 1 + j];
```

```
​
```

```
    int i = 0, j = 0;
```

```
    int k = left;
```

```
​
```

```
    // Merge the temp vectors back
```

```
    // into arr[left..right]
```

```
    while (i < n1 && j < n2) {
```

```
        if (L[i] <= R[j]) {
```

```
            arr[k] = L[i];
```

```
            i++;
```

```
        }
```

```
        else {
```

```
            arr[k] = R[j];
```

```
            j++;
```

```
        }
```

```
        k++;
```

```
    }
```

```
​
```

```
    // Copy the remaining elements of L[],
```

```
    // if there are any
```

```
    while (i < n1) {
```

```
        arr[k] = L[i];
```

```
        i++;
```

```
        k++;
```

```
    }
```

```
​
```

```
    // Copy the remaining elements of R[],
```

```
    // if there are any
```

```
    while (j < n2) {
```

```
        arr[k] = R[j];
```

```
        j++;
```

```
        k++;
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
// begin is for left index and end is right index
```

```
// of the sub-array of arr to be sorted
```

```
void mergeSort(vector<int>& arr, int left, int right){
```

```

```

```
    if (left >= right)
```

```
        return;
```

```
​
```

```
    int mid = left + (right - left) / 2;
```

```
    mergeSort(arr, left, mid);
```

```
    mergeSort(arr, mid + 1, right);
```

```
    merge(arr, left, mid, right);
```

```
}
```

```
​
```

```
// Driver code
```

```
int main(){
```

```

```

```
    vector<int> arr = {38, 27, 43, 10};
```

```
    int n = arr.size();
```

```
​
```

```
    mergeSort(arr, 0, n - 1);
```

```
    for (int i = 0; i < arr.size(); i++)
```

```
        cout << arr[i] << " ";
```

```
    cout << endl;
```

```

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
10 27 38 43

```

### Recurrence Relation of Merge Sort

The recurrence relation of merge sort is:

T(n)={Θ(1)if n=12T(n2)+Θ(n)if n>1T(n) = \\begin{cases} \\Theta(1) & \\text{if } n = 1 \\\ 2T\\left(\\frac{n}{2}\\right) + \\Theta(n) & \\text{if } n > 1 \\end{cases}T(n)={Θ(1)2T(2n​)+Θ(n)​if n=1if n>1​

- T(n) Represents the total time time taken by the algorithm to sort an array of size n.
- 2T(n/2) represents time taken by the algorithm to recursively sort the two halves of the array. Since each half has n/2 elements, we have two recursive calls with input size as (n/2).
- O(n) represents the time taken to merge the two sorted halves

### **Complexity Analysis of Merge Sort**

- **Time Complexity:**
  - **Best Case:** O(n log n), When the array is already sorted or nearly sorted.
  - **Average Case:** O(n log n), When the array is randomly ordered.
  - **Worst Case:** O(n log n), When the array is sorted in reverse order.
- **Auxiliary Space:** O(n), Additional space is required for the temporary array used during merging.

### Applications of Merge Sort:

- Sorting large datasets
- [External sorting](https://www.geeksforgeeks.org/external-sorting/) (when the dataset is too large to fit in memory)
- [Inversion counting](https://www.geeksforgeeks.org/inversion-count-in-array-using-merge-sort/)
- Merge Sort and its variations are used in library methods of programming languages.
  - Its variation [TimSort](https://www.geeksforgeeks.org/timsort/) is used in Python, Java Android and Swift. The main reason why it is preferred to sort non-primitive types is stability which is not there in QuickSort.
  - [Arrays.sort in Java](https://www.geeksforgeeks.org/arrays-sort-in-java-with-examples/) uses QuickSort while [Collections.sort](https://www.geeksforgeeks.org/collections-sort-java-examples/) uses MergeSort.
- It is a preferred algorithm for sorting Linked lists.
- It can be easily parallelized as we can independently sort subarrays and then merge.
- The merge function of merge sort to efficiently solve the problems like [union and intersection of two sorted arrays](https://www.geeksforgeeks.org/union-and-intersection-of-two-sorted-arrays-2/).

### **Advantages and Disadvantages of Merge Sort**

**Advantages**

- **Stability**: Merge sort is a stable sorting algorithm, which means it maintains the relative order of equal elements in the input array.
- **Guaranteed worst-case performance:** Merge sort has a worst-case time complexity of **O(N logN)**, which means it performs well even on large datasets.
- **Simple to implement:** The divide-and-conquer approach is straightforward.
- **Naturally Parallel** : We independently merge subarrays that makes it suitable for parallel processing.

**Disadvantages**

- **Space complexity:** Merge sort requires additional memory to store the merged sub-arrays during the sorting process.
- **Not in-place:** Merge sort is not an in-place sorting algorithm, which means it requires additional memory to store the sorted data. This can be a disadvantage in applications where memory usage is a concern.
- Merge Sort is **Slower than QuickSort in general as** QuickSort is more cache friendly because it works in-place.

**Quick Links:**

- [Merge Sort Based Coding Questions](https://www.geeksforgeeks.org/merge-sort-based-practice-problems/)
- [Bottom up (or Iterative) Merge Sort](https://www.geeksforgeeks.org/iterative-merge-sort/)
- [Recent Articles on Merge Sort](https://www.geeksforgeeks.org/tag/merge-sort/)
- [Top Sorting Interview Questions and Problems](https://www.geeksforgeeks.org/top-sorting-interview-questions-and-problems/)
- [Practice problems on Sorting algorithm](https://www.geeksforgeeks.org/explore?page=1&category[]=Sorting)
- [Quiz on Merge Sort](https://www.geeksforgeeks.org/quiz-mergesort-gq/)

Instream Video Player

Hi. In this video, we are going to talk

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

HLS playlist request error at URL: https://videos.geeksforgeeks.org/68775c21465ee7f0198087d8835736d1gfg-MergeSortIntroduction20241008115902/video.m3u8.

Beginning of dialog window. Escape will cancel and close the window.

TextColorWhiteBlackRedGreenBlueYellowMagentaCyanTransparencyOpaqueSemi-TransparentBackgroundColorBlackWhiteRedGreenBlueYellowMagentaCyanTransparencyOpaqueSemi-TransparentTransparentWindowColorBlackWhiteRedGreenBlueYellowMagentaCyanTransparencyTransparentSemi-TransparentOpaque

Font Size50%75%100%125%150%175%200%300%400%Text Edge StyleNoneRaisedDepressedUniformDropshadowFont FamilyProportional Sans-SerifMonospace Sans-SerifProportional SerifMonospace SerifCasualScriptSmall Caps

Reset restore all settings to the default valuesDone

Close Modal Dialog

End of dialog window.

Merge Sort Introduction

[Visit Course![explore course icon](https://media.geeksforgeeks.org/auth-dashboard-uploads/Vector11.svg)](https://www.geeksforgeeks.org/courses/Data-Structures-With-Python)

![Video Thumbnail](https://media.geeksforgeeks.org/geeksforgeeks/MergeSortIntroduction/MergeSortIntroduction20241008115856-small.png)

## Merge Sort Introduction

![Video Thumbnail](https://media.geeksforgeeks.org/geeksforgeeks/MergetheTwoSortedArrays/MergeTwoSortedArrays20241008120620-small.png)

## Merge the Two Sorted Arrays

![Video Thumbnail](https://media.geeksforgeeks.org/geeksforgeeks/MergeSubarrays/MergeSubarrays20241008120859-small.png)

## Merge Subarrays

![Video Thumbnail](https://media.geeksforgeeks.org/geeksforgeeks/MergeSortAlgorithm/MergeSortAlgorithm20241008131216-small.png)

## Merge Sort Algorithm

Comment


More info

[K](https://www.geeksforgeeks.org/user/kartik/)

[kartik](https://www.geeksforgeeks.org/user/kartik/)

Follow

1.30k

Improve

Article Tags :

- [Divide and Conquer](https://www.geeksforgeeks.org/category/dsa/algorithm/divide-and-conquer/)
- [Sorting](https://www.geeksforgeeks.org/category/dsa/algorithm/sorting/)
- [DSA](https://www.geeksforgeeks.org/category/dsa/)
- [Microsoft](https://www.geeksforgeeks.org/tag/microsoft/)
- [Amazon](https://www.geeksforgeeks.org/tag/amazon/)
- [Oracle](https://www.geeksforgeeks.org/tag/oracle/)
- [Qualcomm](https://www.geeksforgeeks.org/tag/qualcomm/)
- [Goldman Sachs](https://www.geeksforgeeks.org/tag/goldman-sachs/)
- [Snapdeal](https://www.geeksforgeeks.org/tag/snapdeal/)
- [Paytm](https://www.geeksforgeeks.org/tag/paytm/)
- [Target Corporation](https://www.geeksforgeeks.org/tag/target-corporation/)
- [Grofers](https://www.geeksforgeeks.org/tag/grofers/)
- [Boomerang Commerce](https://www.geeksforgeeks.org/tag/boomerang-commerce/)
- [Merge Sort](https://www.geeksforgeeks.org/tag/merge-sort/)

+10 More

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

Like1.30k

![Lightbox](https://www.geeksforgeeks.org/dsa/merge-sort/)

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