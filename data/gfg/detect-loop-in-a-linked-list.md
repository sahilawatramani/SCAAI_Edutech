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

[Open In App](https://geeksforgeeksapp.page.link/?link=https://www.geeksforgeeks.org/detect-loop-in-a-linked-list/?type%3Darticle%26id%3D112&apn=free.programming.programming&isi=1641848816&ibi=org.geeksforgeeks.GeeksforGeeksDev&efr=1)

# Detect Cycle in Linked List

Last Updated : 28 Aug, 2025

Comments

Improve

Suggest changes

478 Likes

Like

Report

Given the head of a singly linked list, determine whether the list contains a cycle.

A cycle exists if, while traversing the list through next pointers, you encounter a node that has already been visited instead of eventually reaching nullptr.

**Examples:**

> **Input**: head: 1 -> 3 -> 4 -> 3
>
> **Output**: true
>
> ![3](https://media.geeksforgeeks.org/wp-content/uploads/20250823130539985074/3.webp)
>
> **Explanation:** The last node of the linked list does not point to NULL; instead, it points to an earlier node in the list, creating a cycle.
>
> **Input:** head: 1 -> 8 -> 3 -> 4 -> NULL
>
> **Output**: false
>
> ![4-](https://media.geeksforgeeks.org/wp-content/uploads/20250823130616534124/4-.webp)
>
> **Explanation:** The last node of the linked list points to NULL, indicating the end of the list.

[Try it on GfG Practice \\
\\
![redirect icon](https://media.geeksforgeeks.org/auth-dashboard-uploads/Group-arrow.svg)](https://www.geeksforgeeks.org/problems/detect-loop-in-linked-list/1)

Table of Content

- [\[Naive Approach\] Using HashSet - O(n) Time and O(n) Space](https://www.geeksforgeeks.org/dsa/detect-loop-in-a-linked-list/#naive-approach-using-hashset-on-time-and-on-space)
- [\[Expected Approach\] Using Floyd's Cycle-Finding Algorithm](https://www.geeksforgeeks.org/dsa/detect-loop-in-a-linked-list/#expected-approach-using-floyds-cyclefinding-algorithm-on-time-and-o1-space)

### \[Naive Approach\] Using HashSet - O(n) Time and O(n) Space

The idea is to insert the nodes in the [Hashset](https://www.geeksforgeeks.org/dsa/hashing-data-structure/) while traversing and whenever a node is encountered that is already present in the hashset (which indicates there's a cycle (loop) in the list) then return true. If the node is NULL, represents the end of Linked List, return false as there is no loop.

Loading Playground...

C++`
`

```
#include <iostream>
```

```
#include <unordered_set>
```

```
using namespace std;
```

```
​
```

```
class Node {
```

```
public:
```

```
    int data;
```

```
    Node* next;
```

```
    Node(int x) {
```

```
        this->data = x;
```

```
        this->next = nullptr;
```

```
    }
```

```
};
```

```
​
```

```
bool detectLoop(Node* head) {
```

```
    unordered_set<Node*>st;
```

```

```

```
    while (head != nullptr) {
```

```
​
```

```
        // if this node is already present
```

```
        // in hashmap it means there is a cycle
```

```
        if (st.find(head) != st.end())
```

```
            return true;
```

```
​
```

```
        // if we are seeing the node for
```

```
        // the first time, insert it in hash
```

```
        st.insert(head);
```

```
​
```

```
        head = head->next;
```

```
    }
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
int main() {
```

```
​
```

```
    Node* head = new Node(1);
```

```
    head->next = new Node(3);
```

```
    head->next->next = new Node(4);
```

```

```

```
    head->next->next->next = head->next;
```

```
​
```

```
    if (detectLoop(head))
```

```
        cout << "true";
```

```
    else
```

```
        cout << "false";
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
true
```

### \[Expected Approach\] Using Floyd's Cycle-Finding Algorithm

> This idea is to use [Floyd's Cycle-Finding Algorithm](https://www.geeksforgeeks.org/dsa/floyds-cycle-finding-algorithm/) to find a loop in a linked list. It uses two pointers slow and fast, fast pointer move two steps ahead and slow will move one step ahead at a time.

**Algorithm:**

- Traverse linked list using two pointers.
- Move one pointer(slow) by one step ahead and another pointer(fast) by two steps ahead.
- If these pointers meet at the same node then there is a loop. If pointers do not meet then the linked list doesn't have a loop.

**Below is the illustration of above algorithm:**

![detect_loop_in_a_cycle_1.webp](https://media.geeksforgeeks.org/wp-content/uploads/20250827152508847020/detect_loop_in_a_cycle_1.webp)![detect_loop_in_a_cycle_1.webp](https://media.geeksforgeeks.org/wp-content/uploads/20250827152508847020/detect_loop_in_a_cycle_1.webp)

![detect_loop_in_a_cycle_2.webp](https://media.geeksforgeeks.org/wp-content/uploads/20250827152508847020/detect_loop_in_a_cycle_1.webp)![detect_loop_in_a_cycle_2.webp](https://media.geeksforgeeks.org/wp-content/uploads/20250827152508847020/detect_loop_in_a_cycle_1.webp)

![detect_loop_in_a_cycle_3.webp](https://media.geeksforgeeks.org/wp-content/uploads/20250827152508847020/detect_loop_in_a_cycle_1.webp)![detect_loop_in_a_cycle_3.webp](https://media.geeksforgeeks.org/wp-content/uploads/20250827152508847020/detect_loop_in_a_cycle_1.webp)

![detect_loop_in_a_cycle_4.webp](https://media.geeksforgeeks.org/wp-content/uploads/20250827152508847020/detect_loop_in_a_cycle_1.webp)![detect_loop_in_a_cycle_4.webp](https://media.geeksforgeeks.org/wp-content/uploads/20250827152508847020/detect_loop_in_a_cycle_1.webp)

![detect_loop_in_a_cycle_5.webp](https://media.geeksforgeeks.org/wp-content/uploads/20250827152508847020/detect_loop_in_a_cycle_1.webp)![detect_loop_in_a_cycle_5.webp](https://media.geeksforgeeks.org/wp-content/uploads/20250827152508847020/detect_loop_in_a_cycle_1.webp)

PreviousPlayNext1 / 5

**Why meeting is guaranteed if a cycle exists ?**

Let: **m** = number of nodes before the cycle starts and **c** = length of the cycle (number of nodes in the loop)

When both pointers enter the cycle: At that point, the difference in steps between fast and slow increases by 1 each turn (because fast moves 1 step more than slow each iteration). This difference is taken modulo c because positions wrap around inside the cycle.

**Mathematically:**

If d is the difference in positions (mod c), then each iteration: d ≡ d + 1 (mod c)

Since 1 and c are coprime, adding 1 repeatedly cycles through all residues 0, 1, 2, …, c-1.

Thus, eventually d ≡ 0 → meaning both pointers are at the same node (meeting point).

For more details about the working & proof of this algorithm, Please refer to this article, [How does Floyd’s Algorithm works](https://www.geeksforgeeks.org/dsa/how-does-floyds-slow-and-fast-pointers-approach-work/).

Loading Playground...

C++`
`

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
class Node {
```

```
public:
```

```
    int data;
```

```
    Node* next;
```

```
    Node(int x) {
```

```
        this->data = x;
```

```
        this->next = nullptr;
```

```
    }
```

```
};
```

```
​
```

```
bool detectLoop(Node* head) {
```

```

```

```
    // Fast and slow pointers
```

```
    // initially points to the head
```

```
    Node *slow = head, *fast = head;
```

```
​
```

```
    // Loop that runs while fast and slow pointer are not
```

```
    // nullptr and not equal
```

```
    while (slow && fast && fast->next) {
```

```
        slow = slow->next;
```

```
        fast = fast->next->next;
```

```
​
```

```
        // If fast and slow pointer points to the same node,
```

```
        // then the cycle is detected
```

```
        if (slow == fast) {
```

```
            return true;
```

```
        }
```

```
    }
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
int main() {
```

```
​
```

```
    Node* head = new Node(1);
```

```
    head->next = new Node(3);
```

```
    head->next->next = new Node(4);
```

```

```

```
    head->next->next->next = head->next;
```

```
​
```

```
    if (detectLoop(head))
```

```
        cout << "true";
```

```
    else
```

```
        cout << "false";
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
true
```

**Time Complexity:** O(n) because in the worst case, both pointers traverse at most n nodes before meeting or terminating, where n is the total number of nodes in the linked list.

**Auxiliary Space:** O(1)

**Related Articles:**

- [Remove loop in Linked List](https://www.geeksforgeeks.org/dsa/detect-and-remove-loop-in-a-linked-list/)
- [Find Starting node of a loop in Linked List](https://www.geeksforgeeks.org/dsa/find-first-node-of-loop-in-a-linked-list/)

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

HLS playlist request error at URL: https://videos.geeksforgeeks.org/83fec7619f1fa77cc9558b8569c6fbf5gfg-Detectloop20240927130120/video.m3u8.

Beginning of dialog window. Escape will cancel and close the window.

TextColorWhiteBlackRedGreenBlueYellowMagentaCyanTransparencyOpaqueSemi-TransparentBackgroundColorBlackWhiteRedGreenBlueYellowMagentaCyanTransparencyOpaqueSemi-TransparentTransparentWindowColorBlackWhiteRedGreenBlueYellowMagentaCyanTransparencyTransparentSemi-TransparentOpaque

Font Size50%75%100%125%150%175%200%300%400%Text Edge StyleNoneRaisedDepressedUniformDropshadowFont FamilyProportional Sans-SerifMonospace Sans-SerifProportional SerifMonospace SerifCasualScriptSmall Caps

Reset restore all settings to the default valuesDone

Close Modal Dialog

End of dialog window.

Detect loop

![Video Thumbnail](https://media.geeksforgeeks.org/geeksforgeeks/Detectloop/Detectloop20240927130115-small.png)

## Detect loop

![Video Thumbnail](https://media.geeksforgeeks.org/courses/DetectLooporCycleinLinkedList/DetectLooporCycleinLinkedList20250220181811-small.png)

## Detect Loop or Cycle in Linked List

Comment


More info

[K](https://www.geeksforgeeks.org/user/kartik/)

[kartik](https://www.geeksforgeeks.org/user/kartik/)

Follow

478

Improve

Article Tags :

- [Linked List](https://www.geeksforgeeks.org/category/dsa/data-structures/linked-list/)
- [DSA](https://www.geeksforgeeks.org/category/dsa/)
- [Linked Lists](https://www.geeksforgeeks.org/tag/linked-list/)
- [loop](https://www.geeksforgeeks.org/tag/loop/)
- [Amazon](https://www.geeksforgeeks.org/tag/amazon/)
- [Samsung](https://www.geeksforgeeks.org/tag/samsung/)
- [Accolite](https://www.geeksforgeeks.org/tag/accolite/)
- [MAQ Software](https://www.geeksforgeeks.org/tag/maq-software/)
- [Tortoise-Hare-Approach](https://www.geeksforgeeks.org/tag/tortoise-hare-approach/)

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

Like478

![Lightbox](https://www.geeksforgeeks.org/dsa/detect-loop-in-a-linked-list/)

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