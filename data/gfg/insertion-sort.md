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

[Open In App](https://geeksforgeeksapp.page.link/?link=https://www.geeksforgeeks.org/insertion-sort-algorithm/?type%3Darticle%26id%3D142307&apn=free.programming.programming&isi=1641848816&ibi=org.geeksforgeeks.GeeksforGeeksDev&efr=1)

# Insertion Sort Algorithm

Last Updated : 23 Jul, 2025

Comments

Improve

Suggest changes

822 Likes

Like

Report

**Insertion sort** is a simple sorting algorithm that works by iteratively inserting each element of an unsorted list into its correct position in a sorted portion of the list. It is like sorting playing cards in your hands. You split the cards into two groups: the sorted cards and the unsorted cards. Then, you pick a card from the unsorted group and put it in the right place in the sorted group.

- We start with the second element of the array as the first element is assumed to be sorted.
- Compare the second element with the first element if the second element is smaller then swap them.
- Move to the third element, compare it with the first two elements, and put it in its correct position
- Repeat until the entire array is sorted.

![Insertion-Sort--1.webp](https://media.geeksforgeeks.org/wp-content/uploads/20250322120814021166/Insertion-Sort--1.webp)![Insertion-Sort--1.webp](https://media.geeksforgeeks.org/wp-content/uploads/20250322120814021166/Insertion-Sort--1.webp)

![Insertion-Sort--2.webp](https://media.geeksforgeeks.org/wp-content/uploads/20250322120813676040/Insertion-Sort--2.webp)![Insertion-Sort--2.webp](https://media.geeksforgeeks.org/wp-content/uploads/20250322120813676040/Insertion-Sort--2.webp)

![Insertion-Sort--3.webp](https://media.geeksforgeeks.org/wp-content/uploads/20250322120813423266/Insertion-Sort--3.webp)![Insertion-Sort--3.webp](https://media.geeksforgeeks.org/wp-content/uploads/20250322120813423266/Insertion-Sort--3.webp)

![Insertion-Sort--4.webp](https://media.geeksforgeeks.org/wp-content/uploads/20250322120812765435/Insertion-Sort--4.webp)![Insertion-Sort--4.webp](https://media.geeksforgeeks.org/wp-content/uploads/20250322120812765435/Insertion-Sort--4.webp)

![Insertion-Sort--5.webp](https://media.geeksforgeeks.org/wp-content/uploads/20250322120812115216/Insertion-Sort--5.webp)![Insertion-Sort--5.webp](https://media.geeksforgeeks.org/wp-content/uploads/20250322120812115216/Insertion-Sort--5.webp)

PreviousPauseNext1 / 5

[Try it on GfG Practice \\
\\
![redirect icon](https://media.geeksforgeeks.org/auth-dashboard-uploads/Group-arrow.svg)](https://www.geeksforgeeks.org/problems/insertion-sort/1)

Loading Playground...

C++`
`

```
// C++ program for implementation of Insertion Sort
```

```
#include <iostream>
```

```
using namespace std;
```

```
​
```

```
/* Function to sort array using insertion sort */
```

```
void insertionSort(int arr[], int n)
```

```
{
```

```
    for (int i = 1; i < n; ++i) {
```

```
        int key = arr[i];
```

```
        int j = i - 1;
```

```
​
```

```
        /* Move elements of arr[0..i-1], that are
```

```
           greater than key, to one position ahead
```

```
           of their current position */
```

```
        while (j >= 0 && arr[j] > key) {
```

```
            arr[j + 1] = arr[j];
```

```
            j = j - 1;
```

```
        }
```

```
        arr[j + 1] = key;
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
/* A utility function to print array of size n */
```

```
void printArray(int arr[], int n)
```

```
{
```

```
    for (int i = 0; i < n; ++i)
```

```
        cout << arr[i] << " ";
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
// Driver method
```

```
int main()
```

```
{
```

```
    int arr[] = { 12, 11, 13, 5, 6 };
```

```
    int n = sizeof(arr) / sizeof(arr[0]);
```

```
​
```

```
    insertionSort(arr, n);
```

```
    printArray(arr, n);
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

```
​
```

```
/* This code is contributed by Hritik Shah. */
```

CJavaPythonC#JavaScriptPHP

**Output**

```
5 6 11 12 13

```

### **Illustration**

![Insertion-sorting](https://media.geeksforgeeks.org/wp-content/uploads/20240802210251/Insertion-sorting.png)

> **arr = {23, 1, 10, 5, 2}**
>
> **Initial:**
>
> - Current element is **23**
> - The first element in the array is assumed to be sorted.
> - The sorted part until **0th** index is : **\[23\]**
>
> **First Pass:**
>
> - Compare **1** with **23** (current element with the sorted part).
> - Since **1** is smaller, insert **1** before **23** .
> - The sorted part until **1st** index is: **\[1, 23\]**
>
> **Second Pass:**
>
> - Compare **10** with **1** and **23** (current element with the sorted part).
> - Since **10** is greater than **1** and smaller than **23** , insert **10** between **1** and **23** .
> - The sorted part until **2nd** index is: **\[1, 10, 23\]**
>
> **Third Pass:**
>
> - Compare **5** with **1** , **10** , and **23** (current element with the sorted part).
> - Since **5** is greater than **1** and smaller than **10** , insert **5** between **1** and **10**
> - The sorted part until **3rd** index is **: \[1, 5, 10, 23\]**
>
> **Fourth Pass:**
>
> - Compare **2** with **1, 5, 10** , and **23** (current element with the sorted part).
> - Since **2** is greater than **1** and smaller than **5** insert **2** between **1** and **5** .
> - The sorted part until **4th** index is: **\[1, 2, 5, 10, 23\]**
>
> **Final Array:**
>
> - The sorted array is: **\[1, 2, 5, 10, 23\]**

### Complexity Analysis of Insertion Sort

**Time Complexity**

- **Best case: O(n)**, If the list is already sorted, where n is the number of elements in the list.
- **Average case: O(n** ****2**** **)**, If the list is randomly ordered
- **Worst case: O(n** ****2**** **)**, If the list is in reverse order

**Space Complexity**

- **Auxiliary Space:** O(1), Insertion sort requires **O(1)** additional space, making it a space-efficient sorting algorithm.

Please refer [Complexity Analysis of Insertion Sort](https://www.geeksforgeeks.org/dsa/time-and-space-complexity-of-insertion-sort-algorithm/) for details.

### **Advantages and** Disadvantages **of Insertion Sort**

**Advantages**

- Simple and easy to implement.
- **Stable** sorting algorithm.
- Efficient for small lists and nearly sorted lists.
- Space-efficient as it is an in-place algorithm.
- Adoptive. the [number of inversions](https://www.geeksforgeeks.org/dsa/inversion-count-in-array-using-merge-sort/) is directly proportional to number of swaps. For example, no swapping happens for a sorted array and it takes O(n) time only.

**Disadvantages**

- Inefficient for large lists.
- Not as efficient as other sorting algorithms (e.g., merge sort, quick sort) for most cases.

### Applications **of Insertion Sort**

Insertion sort is commonly used in situations where:

- The list is small or nearly sorted.
- Simplicity and stability are important.
- Used as a subroutine in [Bucket Sort](https://www.geeksforgeeks.org/dsa/bucket-sort-2/)
- Can be useful when array is already almost sorted (very few [inversions](https://www.geeksforgeeks.org/dsa/inversion-count-in-array-using-merge-sort/))
- Since Insertion sort is suitable for small sized arrays, it is used in [Hybrid Sorting algorithms](https://www.geeksforgeeks.org/dsa/advanced-quick-sort-hybrid-algorithm/) along with other efficient algorithms like Quick Sort and Merge Sort. When the subarray size becomes small, we switch to insertion sort in these recursive algorithms. For example [IntroSort](https://www.geeksforgeeks.org/dsa/introsort-or-introspective-sort/) and [TimSort](https://www.geeksforgeeks.org/dsa/timsort/) use insertions sort.

**What are the Boundary Cases of the Insertion Sort algorithm?**

> Insertion sort takes the maximum time to sort if elements are sorted in reverse order. And it takes minimum time (Order of n) when elements are already sorted.

**What is the Algorithmic Paradigm of the Insertion Sort algorithm?**

> The Insertion Sort algorithm follows an incremental approach.

**Is Insertion Sort an in-place sorting algorithm?**

> Yes, insertion sort is an in-place sorting algorithm.

**Is Insertion Sort a stable algorithm?**

> Yes, insertion sort is a stable sorting algorithm.

**When is the Insertion Sort algorithm used?**

> Insertion sort is used when number of elements is small. It can also be useful when the input array is almost sorted, and only a few elements are misplaced in a complete big array.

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

The media could not be loaded, either because the server or network failed or because the format is not supported.

Beginning of dialog window. Escape will cancel and close the window.

TextColorWhiteBlackRedGreenBlueYellowMagentaCyanTransparencyOpaqueSemi-TransparentBackgroundColorBlackWhiteRedGreenBlueYellowMagentaCyanTransparencyOpaqueSemi-TransparentTransparentWindowColorBlackWhiteRedGreenBlueYellowMagentaCyanTransparencyTransparentSemi-TransparentOpaque

Font Size50%75%100%125%150%175%200%300%400%Text Edge StyleNoneRaisedDepressedUniformDropshadowFont FamilyProportional Sans-SerifMonospace Sans-SerifProportional SerifMonospace SerifCasualScriptSmall Caps

Reset restore all settings to the default valuesDone

Close Modal Dialog

End of dialog window.

Insertion Sort Algorithm

Comment


More info

[K](https://www.geeksforgeeks.org/user/kartik/)

[kartik](https://www.geeksforgeeks.org/user/kartik/)

Follow

822

Improve

Article Tags :

- [Sorting](https://www.geeksforgeeks.org/category/dsa/algorithm/sorting/)
- [DSA](https://www.geeksforgeeks.org/category/dsa/)
- [Cisco](https://www.geeksforgeeks.org/tag/cisco/)
- [Dell](https://www.geeksforgeeks.org/tag/dell/)
- [MAQ Software](https://www.geeksforgeeks.org/tag/maq-software/)
- [Juniper Networks](https://www.geeksforgeeks.org/tag/juniper-networks/)
- [Grofers](https://www.geeksforgeeks.org/tag/grofers/)
- [Veritas](https://www.geeksforgeeks.org/tag/veritas/)
- [Accenture](https://www.geeksforgeeks.org/tag/accenture/)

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

Like822

![Lightbox](https://www.geeksforgeeks.org/dsa/insertion-sort-algorithm/)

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