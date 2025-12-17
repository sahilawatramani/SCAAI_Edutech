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

[Open In App](https://geeksforgeeksapp.page.link/?link=https://www.geeksforgeeks.org/doubly-linked-list/?type%3Darticle%26id%3D1172604&apn=free.programming.programming&isi=1641848816&ibi=org.geeksforgeeks.GeeksforGeeksDev&efr=1)

# Doubly Linked List Tutorial

Last Updated : 10 Sep, 2025

Comments

Improve

Suggest changes

18 Likes

Like

Report

A doubly linked list is a more complex data structure than a singly linked list, but it offers several advantages. The main advantage of a doubly linked list is that it allows for efficient traversal of the list in both directions. This is because each node in the list contains a pointer to the previous node and a pointer to the next node. This allows for quick and easy insertion and deletion of nodes from the list, as well as efficient traversal of the list in both directions.

![11](https://media.geeksforgeeks.org/wp-content/uploads/20250827100441798494/11.webp)

### Representation of Doubly Linked List in Data Structure

In a data structure, a doubly linked list is represented using nodes that have three fields:

1. Data
2. A pointer to the next node ( **next**)
3. A pointer to the previous node ( **prev**)

![22](https://media.geeksforgeeks.org/wp-content/uploads/20250827100603409157/22.webp)

### Node Definition

Here is how a node in a Doubly Linked List is typically represented:

[Try it on GfG Practice \\
\\
![redirect icon](https://media.geeksforgeeks.org/auth-dashboard-uploads/Group-arrow.svg)](https://www.geeksforgeeks.org/problems/display-doubly-linked-list--154650/1)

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
    // To store the Value or data
```

```
    int data;
```

```
​
```

```
    // Pointer to point the Previous Element
```

```
    Node* prev;
```

```
​
```

```
    // Pointer to point the Next Element
```

```
    Node* next;
```

```
​
```

```
    // Constructor
```

```
    Node(int d) {
```

```
        data = d;
```

```
        prev = nullptr;
```

```
        next = nullptr;
```

```
    }
```

```
};
```

JavaPythonC#JavaScript

> Each node in a **Doubly Linked List** contains the **data** it holds, a pointer to the **next** node in the list, and a pointer to the **previous** node in the list. By linking these nodes together through the **next** and **prev** pointers, we can traverse the list in both directions (forward and backward), which is a key feature of a Doubly Linked List.

### Creating a Doubly Linked List with 4 Nodes

Create the head node.

- Allocate a node and set head to it. Its prev and next should be null/None.

Create the next node and link it to head.

- head.next = new Node(value2)
- head.next.prev = head

Create further nodes the same way.

- For the third node:

=\> head.next.next = new Node(value3)

=\> head.next.next.prev = head.next
- Repeat until you have the required nodes.

Ensure the tail's next is null.

The last node you created must have next == null

Set / keep track of head (and optionally tail).

Use head to access the list from the front. Keeping a tail pointer simplifies appends.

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
    Node* prev;
```

```
    Node* next;
```

```
​
```

```
    Node(int value) {
```

```
        data = value;
```

```
        prev = nullptr;
```

```
        next = nullptr;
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
int main() {
```

```
    // Create the first node (head of the list)
```

```
    Node* head = new Node(10);
```

```
​
```

```
    // Create and link the second node
```

```
    head->next = new Node(20);
```

```
    head->next->prev = head;
```

```
​
```

```
    // Create and link the third node
```

```
    head->next->next = new Node(30);
```

```
    head->next->next->prev = head->next;
```

```
​
```

```
    // Create and link the fourth node
```

```
    head->next->next->next = new Node(40);
```

```
    head->next->next->next->prev = head->next->next;
```

```
​
```

```
    // Traverse the list forward and print elements
```

```
    Node* temp = head;
```

```
    while (temp != nullptr) {
```

```
        cout << temp->data;
```

```
        if (temp->next != nullptr) {
```

```
            cout << " <-> ";
```

```
        }
```

```
        temp = temp->next;
```

```
    }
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
10 <-> 20 <-> 30 <-> 40
```

### Application of Doubly Linked List

![1.webp](https://media.geeksforgeeks.org/wp-content/uploads/20250827103359975504/1.webp)![1.webp](https://media.geeksforgeeks.org/wp-content/uploads/20250827103359975504/1.webp)

![2-.webp](https://media.geeksforgeeks.org/wp-content/uploads/20250827103400289155/2-.webp)![2-.webp](https://media.geeksforgeeks.org/wp-content/uploads/20250827103400289155/2-.webp)

![3-.webp](https://media.geeksforgeeks.org/wp-content/uploads/20250827103400676646/3-.webp)![3-.webp](https://media.geeksforgeeks.org/wp-content/uploads/20250827103400676646/3-.webp)

PreviousPauseNext1 / 3

### Advantages of Doubly Linked List

1. Bidirectional Traversal

=\> You can traverse forward (using next) as well as backward (using prev).
2. Efficient Deletion

=\> Given a pointer to a node, you can delete it in O(1) time (no need to traverse from the head), since you can update both prev and next.
3. Insertion at Both Ends

=\> Insertion at head or tail is efficient because you can update both directions easily.
4. Easy to Implement Deque / Navigation Features

=\> Useful for undo/redo, browser history, and music playlist navigation, where both forward and backward movement is needed.

### Disadvantages of Doubly Linked List

1. Extra Memory Per Node

=\> Each node requires an additional pointer (prev), making DLL more memory-consuming than singly linked list.
2. More Complex Implementation

=\> Both prev and next must be handled carefully during insertion and deletion, which increases chances of errors (broken links, null pointer issues)
3. Slower Operations Due to Overhead

=\> Extra pointer manipulations during insertion/deletion cause slightly more overhead compared to singly linked list.
4. Not Cache-Friendly

=\> Like singly linked list, nodes are scattered in memory, so traversals may be slower compared to arrays due to poor locality of reference.

### Common Operation in Doubly Linked List

- **Traversal** : [Display Linked List Elements](https://www.geeksforgeeks.org/dsa/traversal-in-doubly-linked-list/)
- **Insertion** : [At the Beginning](https://www.geeksforgeeks.org/dsa/insert-a-node-at-frontbeginning-of-doubly-linked-list/), [At the End](https://www.geeksforgeeks.org/dsa/insert-a-node-at-the-end-of-doubly-linked-list/) and [At the specific position](https://www.geeksforgeeks.org/dsa/insert-a-node-at-a-specific-position-in-doubly-linked-list/)
- **Deletion**: [From the Beginning](https://www.geeksforgeeks.org/dsa/deletion-at-beginning-removal-of-first-node-in-a-doubly-linked-list/), [From End](https://www.geeksforgeeks.org/dsa/deletion-at-end-removal-of-last-node-in-a-doubly-linked-list/) and [From a Specific Position](https://www.geeksforgeeks.org/dsa/delete-doubly-linked-list-node-given-position/)

Comment


More info

[H](https://www.geeksforgeeks.org/user/harendrakumar123/)

[harendrakumar123](https://www.geeksforgeeks.org/user/harendrakumar123/)

Follow

18

Improve

Article Tags :

- [DSA](https://www.geeksforgeeks.org/category/dsa/)
- [doubly linked list](https://www.geeksforgeeks.org/tag/doubly-linked-list/)
- [DSA Tutorials](https://www.geeksforgeeks.org/tag/dsa-tutorials/)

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

Like18

![Lightbox](https://www.geeksforgeeks.org/dsa/doubly-linked-list/)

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