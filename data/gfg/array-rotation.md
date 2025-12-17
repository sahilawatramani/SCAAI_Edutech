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

[Open In App](https://geeksforgeeksapp.page.link/?link=https://www.geeksforgeeks.org/array-rotation/?type%3Darticle%26id%3D2398&apn=free.programming.programming&isi=1641848816&ibi=org.geeksforgeeks.GeeksforGeeksDev&efr=1)

# Rotate an Array by d - Counterclockwise or Left

Last Updated : 23 Jul, 2025

Comments

Improve

Suggest changes

1.34k Likes

Like

Report

Given an array of integers **arr\[\]** of size **n**, the task is to **rotate** the array elements to the **left** by **d** positions.

**Examples:**

> **Input:** arr\[\] = {1, 2, 3, 4, 5, 6}, d = 2
>
> **Output:**{3, 4, 5, 6, 1, 2}
>
> **Explanation**: After first left rotation, arr\[\] becomes {2, 3, 4, 5, 6, 1} and after the second rotation, arr\[\] becomes {3, 4, 5, 6, 1, 2}
>
> **Input:** arr\[\] = {1, 2, 3}, d = 4
>
> **Output:**{2, 3, 1}
>
> **Explanation:** The array is rotated as follows:
>
> - After first left rotation, arr\[\] = {2, 3, 1}
> - After second left rotation, arr\[\] = {3, 1, 2}
> - After third left rotation, arr\[\] = {1, 2, 3}
> - After fourth left rotation, arr\[\] = {2, 3, 1}

[Try it on GfG Practice \\
\\
![redirect icon](https://media.geeksforgeeks.org/auth-dashboard-uploads/Group-arrow.svg)](https://www.geeksforgeeks.org/problems/rotate-array-by-n-elements-1587115621/1)

Table of Content

- [\[Naive Approach\] Rotate one by one - O(n \* d) Time and O(1) Space](https://www.geeksforgeeks.org/dsa/array-rotation/#naive-approach-rotate-one-by-one-on-d-time-and-o1-space)
- [\[Better Approach\] Using Temporary Array - O(n) Time and O(n) Space](https://www.geeksforgeeks.org/dsa/array-rotation/#better-approach-using-temporary-array-on-time-and-on-space)
- [\[Expected Approach 1\] Using Juggling Algorithm - O(n) Time and O(1) Space](https://www.geeksforgeeks.org/dsa/array-rotation/#expected-approach-1-using-juggling-algorithm-on-time-and-o1-space)
- [\[Expected Approach 2\] Using Reversal Algorithm - O(n) Time and O(1) Space](https://www.geeksforgeeks.org/dsa/array-rotation/#expected-approach-2-using-reversal-algorithm-on-time-and-o1-space)

### **\[Naive Approach\] Rotate one by one - O(n \* d) Time and O(1) Space**

> In each iteration, shift the elements by one position to the left in a **circular** fashion (the first element becomes the last). Perform this operation **d** times to rotate the elements to the left by d positions.

**Illustration:**

> Let us take **arr\[\] = {1, 2, 3, 4, 5, 6}**, **d = 2**.
>
> **First Step:**
>
>         =\> Rotate to left by one position.
>
>         => **arr\[\] = {2, 3, 4, 5, 6, 1}**
>
> **Second Step:**
>
>         =\> Rotate again to left by one position
>
>         => **arr\[\] = {3, 4, 5, 6, 1, 2}**
>
> Rotation is done 2 times.
>
> So the array becomes **arr\[\] = {3, 4, 5, 6, 1, 2}**

Loading Playground...

C++`
`

```
// C++ Program to left rotate the array by d positions
```

```
// by rotating one element at a time
```

```
​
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
// Function to left rotate array by d positions
```

```
void rotateArr(vector<int>& arr, int d) {
```

```
    int n = arr.size();
```

```

```

```
    // Repeat the rotation d times
```

```
    for (int i = 0; i < d; i++) {
```

```

```

```
        // Left rotate the array by one position
```

```
        int first = arr[0];
```

```
        for (int j = 0; j < n - 1; j++) {
```

```
            arr[j] = arr[j + 1];
```

```
        }
```

```
        arr[n - 1] = first;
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
    vector<int> arr = { 1, 2, 3, 4, 5, 6 };
```

```
    int d = 2;
```

```
​
```

```
    rotateArr(arr, d);
```

```
​
```

```
    for (int i = 0; i < arr.size(); i++)
```

```
        cout << arr[i] << " ";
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

CJavaPythonC#Javascript

**Output**

```
3 4 5 6 1 2
```

**Time Complexity:** O(n\*d), the outer loop runs **`d`** times, and within each iteration, the inner loop shifts all **n** elements of the array by one position, resulting in a total of **`n*d`** operations.

**Auxiliary Space:** O(1)

### **\[Better Approach\] Using Temporary Array - O(n) Time and O(n) Space**

This problem can be solved using the below idea:

> The idea is to use a temporary array of size **n**, where **n** is the length of the original array. If we left rotate the array by **d** positions, the last **n - d** elements will be at the front and the first **d** elements will be at the end.
>
> - Copy the **last (n - d)** **elements** of original array into the first **n - d** positions of temporary array.
> - Then copy the **first d elements** of the original array to the end of temporary array.
> - Finally, **copy all the elements** of temporary array back into the original array.

**Working:**

![Rotation-using-Temp-1.webp](https://media.geeksforgeeks.org/wp-content/uploads/20240920193743/Rotation-using-Temp-1.webp)![Rotation-using-Temp-1.webp](https://media.geeksforgeeks.org/wp-content/uploads/20240920193743/Rotation-using-Temp-1.webp)

![Rotation-using-Temp-2.webp](https://media.geeksforgeeks.org/wp-content/uploads/20240920193743/Rotation-using-Temp-1.webp)![Rotation-using-Temp-2.webp](https://media.geeksforgeeks.org/wp-content/uploads/20240920193743/Rotation-using-Temp-1.webp)

![Rotation-using-Temp-3.webp](https://media.geeksforgeeks.org/wp-content/uploads/20240920193743/Rotation-using-Temp-1.webp)![Rotation-using-Temp-3.webp](https://media.geeksforgeeks.org/wp-content/uploads/20240920193743/Rotation-using-Temp-1.webp)

![Rotation-using-Temp-4.webp](https://media.geeksforgeeks.org/wp-content/uploads/20240920193743/Rotation-using-Temp-1.webp)![Rotation-using-Temp-4.webp](https://media.geeksforgeeks.org/wp-content/uploads/20240920193743/Rotation-using-Temp-1.webp)

PreviousPlayNext1 / 4

Below is the implementation of the algorithm:

Loading Playground...

C++`
`

```
// C++ Program to left rotate the array by d positions
```

```
// using temporary array
```

```
​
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
// Function to rotate vector
```

```
void rotateArr(vector<int>& arr, int d) {
```

```
    int n = arr.size();
```

```
​
```

```
    // Handle case when d > n
```

```
    d %= n;
```

```

```

```
    // Storing rotated version of array
```

```
    vector<int> temp(n);
```

```
​
```

```
    // Copy last n - d elements to the front of temp
```

```
    for (int i = 0; i < n - d; i++)
```

```
        temp[i] = arr[d + i];
```

```
​
```

```
    // Copy the first d elements to the back of temp
```

```
    for (int i = 0; i < d; i++)
```

```
        temp[n - d + i] = arr[i];
```

```
​
```

```
    // Copying the elements of temp in arr
```

```
    // to get the final rotated vector
```

```
    for (int i = 0; i < n; i++)
```

```
        arr[i] = temp[i];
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
    vector<int> arr = { 1, 2, 3, 4, 5, 6 };
```

```
    int d = 2;
```

```
​
```

```
    rotateArr(arr, d);
```

```
​
```

```
    // Print the rotated vector
```

```
    for (int i = 0; i < arr.size(); i++)
```

```
        cout << arr[i] << " ";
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

CJavaPythonC#Javascript

**Output**

```
3 4 5 6 1 2
```

**Time Complexity:** O(n), as we are visiting each element only twice.

**Auxiliary Space:** O(n), as we are using an additional temporary array.

### **\[Expected Approach 1\] Using Juggling Algorithm - O(n) Time and O(1) Space**

> The idea is to use Juggling Algorithm which is based on rotating elements in **cycles**. Each cycle is **independent** and represents a group of elements that will shift among themselves during the rotation. If the starting index of a cycle is **i,** then next elements of the cycle can be found at indices **(i + d) % n**, **(i + 2d) % n**, **(i + 3d) % n** ... and so on till we return to the original index i.
>
> So for any index **i**, we know that after rotation, the element that will occupy this position is **arr\[(i + d) % n\]**. Consequently, for every index in the cycle, we will place the element that should be in that position after the rotation is completed.
>
> **Please refer** [**Juggling Algorithm for Array Rotation**](https://www.geeksforgeeks.org/dsa/juggling-algorithm-for-array-rotation/) **to know more about the implementation.**

**Time Complexity:** O(n)

**Auxiliary Space:** O(1)

### **\[Expected Approach 2\] Using Reversal Algorithm - O(n) Time and O(1) Space**

> The idea is based on the observation that if we left rotate the array by **d** positions, the last **(n - d)** elements will be at the front and the first **d** elements will be at the end.
>
> - **Reverse** the subarray containing the **first d** elements of the array.
> - **Reverse** the subarray containing the **last (n - d)** elements of the array.
> - Finally, **reverse all the elements** of the array.

**Working:**

![Left-Rotation-using-Reversal-Algorithm-1.webp](https://media.geeksforgeeks.org/wp-content/uploads/20240920193509/Left-Rotation-using-Reversal-Algorithm-1.webp)![Left-Rotation-using-Reversal-Algorithm-1.webp](https://media.geeksforgeeks.org/wp-content/uploads/20240920193509/Left-Rotation-using-Reversal-Algorithm-1.webp)

![Left-Rotation-using-Reversal-Algorithm-2.webp](https://media.geeksforgeeks.org/wp-content/uploads/20240920193509/Left-Rotation-using-Reversal-Algorithm-1.webp)![Left-Rotation-using-Reversal-Algorithm-2.webp](https://media.geeksforgeeks.org/wp-content/uploads/20240920193509/Left-Rotation-using-Reversal-Algorithm-1.webp)

![Left-Rotation-using-Reversal-Algorithm-3.webp](https://media.geeksforgeeks.org/wp-content/uploads/20240920193509/Left-Rotation-using-Reversal-Algorithm-1.webp)![Left-Rotation-using-Reversal-Algorithm-3.webp](https://media.geeksforgeeks.org/wp-content/uploads/20240920193509/Left-Rotation-using-Reversal-Algorithm-1.webp)

![Left-Rotation-using-Reversal-Algorithm-4.webp](https://media.geeksforgeeks.org/wp-content/uploads/20240920193509/Left-Rotation-using-Reversal-Algorithm-1.webp)![Left-Rotation-using-Reversal-Algorithm-4.webp](https://media.geeksforgeeks.org/wp-content/uploads/20240920193509/Left-Rotation-using-Reversal-Algorithm-1.webp)

PreviousPlayNext1 / 4

Below is the implementation of the algorithm:

Loading Playground...

C++`
`

```
// C++ Code to left rotate an array using Reversal Algorithm
```

```
​
```

```
#include <bits/stdc++.h>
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
// Function to rotate an array by d elements to the left
```

```
void rotateArr(vector<int>& arr, int d) {
```

```
    int n = arr.size();
```

```

```

```
    // Handle the case where d > size of array
```

```
    d %= n;
```

```

```

```
    // Reverse the first d elements
```

```
    reverse(arr.begin(), arr.begin() + d);
```

```
​
```

```
    // Reverse the remaining n-d elements
```

```
    reverse(arr.begin() + d, arr.end());
```

```

```

```
    // Reverse the entire array
```

```
    reverse(arr.begin(), arr.end());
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
    vector<int> arr = { 1, 2, 3, 4, 5, 6 };
```

```
    int d = 2;
```

```

```

```
    rotateArr(arr, d);
```

```

```

```
    for (int i = 0; i < arr.size(); i++)
```

```
        cout << arr[i] << " ";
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
3 4 5 6 1 2
```

**Time complexity:** O(n), as we are visiting each element exactly twice.

**Auxiliary Space:** O(1)

Instream Video Player

Video Player is loading.

Play Video

Play

Mute

Current Time

/

Duration

Loaded: 0%

Stream Type LIVE

Seek to live, currently behind liveLIVE

Remaining Time -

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

HLS playlist request error at URL: https://cdnvideos.geeksforgeeks.org/00074eb6f7fec07400e49ddededbf628gfg-18thNovRotateanArraynew2024111214263920241125130053/video.m3u8.

Beginning of dialog window. Escape will cancel and close the window.

TextColorWhiteBlackRedGreenBlueYellowMagentaCyanTransparencyOpaqueSemi-TransparentBackgroundColorBlackWhiteRedGreenBlueYellowMagentaCyanTransparencyOpaqueSemi-TransparentTransparentWindowColorBlackWhiteRedGreenBlueYellowMagentaCyanTransparencyTransparentSemi-TransparentOpaque

Font Size50%75%100%125%150%175%200%300%400%Text Edge StyleNoneRaisedDepressedUniformDropshadowFont FamilyProportional Sans-SerifMonospace Sans-SerifProportional SerifMonospace SerifCasualScriptSmall Caps

Reset restore all settings to the default valuesDone

Close Modal Dialog

End of dialog window.

Rotate an Array

[Visit Course![explore course icon](https://media.geeksforgeeks.org/auth-dashboard-uploads/Vector11.svg)](https://www.geeksforgeeks.org/courses/gfg-160-series)

Comment


More info

[K](https://www.geeksforgeeks.org/user/kartik/)

[kartik](https://www.geeksforgeeks.org/user/kartik/)

Follow

1.34k

Improve

Article Tags :

- [Greedy](https://www.geeksforgeeks.org/category/dsa/algorithm/greedy/)
- [DSA](https://www.geeksforgeeks.org/category/dsa/)
- [Arrays](https://www.geeksforgeeks.org/category/dsa/data-structures/c-arrays/)
- [Amazon](https://www.geeksforgeeks.org/tag/amazon/)
- [MAQ Software](https://www.geeksforgeeks.org/tag/maq-software/)
- [SAP Labs](https://www.geeksforgeeks.org/tag/sap-labs/)
- [MakeMyTrip](https://www.geeksforgeeks.org/tag/makemytrip/)
- [rotation](https://www.geeksforgeeks.org/tag/rotation/)
- [Wipro](https://www.geeksforgeeks.org/tag/wipro/)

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

Like1.34k

![Lightbox](https://www.geeksforgeeks.org/dsa/array-rotation/)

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