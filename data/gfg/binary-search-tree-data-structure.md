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

[Open In App](https://geeksforgeeksapp.page.link/?link=https://www.geeksforgeeks.org/binary-search-tree-data-structure/?type%3Darticle%26id%3D1155800&apn=free.programming.programming&isi=1641848816&ibi=org.geeksforgeeks.GeeksforGeeksDev&efr=1)

# Binary Search Tree

Last Updated : 04 Sep, 2025

Comments

Improve

Suggest changes

21 Likes

Like

Report

A **Binary Search Tree (BST)** is a type of binary tree data structure in which each node contains a unique key and satisfies a specific ordering property:

- All nodes in the left subtree of a node contain values **strictly less** than the node’s value.
- All nodes in the right subtree of a node contain values **strictly greater** than the node’s value.

This structure enables efficient operations for searching, insertion, and deletion of elements, especially when the tree remains balanced.

![bst1.webp](https://media.geeksforgeeks.org/wp-content/uploads/20250904151404492797/bst1.webp)![bst1.webp](https://media.geeksforgeeks.org/wp-content/uploads/20250904151404492797/bst1.webp)

![bst2.webp](https://media.geeksforgeeks.org/wp-content/uploads/20250904151404252799/bst2.webp)![bst2.webp](https://media.geeksforgeeks.org/wp-content/uploads/20250904151404252799/bst2.webp)

PreviousPauseNext1 / 2

### Key Characteristics of a BST:

- **Hierarchical Structure**: A BST is composed of nodes, each having up to two children, forming a tree-like hierarchy with a single root node at the top.
- **Ordering Property**: For every node in the BST, all values in the left subtree are smaller, and all values in the right subtree are larger than the node’s value. This rule holds recursively for all subtrees.
- **Efficient Operations**: In a balanced BST, operations like search, insertion, and deletion can be performed in **O(log n)** time. In the worst-case (unbalanced), these degrade to **O(n)**. With self-balancing BSTs like AVL and Red Black Trees, we can ensure the worst case as O(Log n).
- **Recursive Nature**: Each left or right subtree of a node in a BST is itself a BST, allowing recursive algorithms to naturally process the tree.
- **Practical Applications**: BSTs are widely used in database indexing, symbol tables, range queries, and are foundational for advanced structures like AVL trees, Red-Black trees. In problem solving, BSTs are used in problems where we need to maintain sorted stream of data.

## **Introduction to Binary Search:**

- [Introduction to BST](https://www.geeksforgeeks.org/dsa/introduction-to-binary-search-tree/)
- [Applications of BST](https://www.geeksforgeeks.org/dsa/applications-of-bst/)

## **Basic Operations on BST:**

- [Insertion in BST](https://www.geeksforgeeks.org/dsa/insertion-in-binary-search-tree/)
- [Searching in BST](https://www.geeksforgeeks.org/dsa/binary-search-tree-set-1-search-and-insertion/)
- [Deletion in BST](https://www.geeksforgeeks.org/dsa/deletion-in-binary-search-tree/)
- [Minimum in BST](https://www.geeksforgeeks.org/dsa/find-the-minimum-element-in-a-binary-search-tree/)
- [Maximum in BST](https://www.geeksforgeeks.org/dsa/find-the-node-with-maximum-value-in-a-binary-search-tree/)
- [Floor in BST](https://www.geeksforgeeks.org/dsa/floor-in-binary-search-tree-bst/)
- [Ceil in BST](https://www.geeksforgeeks.org/dsa/floor-and-ceil-from-a-bst/)
- [Inorder Successor in BST](https://www.geeksforgeeks.org/dsa/inorder-successor-in-binary-search-tree/)
- [Inorder Predecessor in BST](https://www.geeksforgeeks.org/dsa/inorder-predecessor-in-binary-search-tree/)
- [Handling duplicates in BST](https://www.geeksforgeeks.org/dsa/how-to-handle-duplicates-in-binary-search-tree/)

## **Easy Standard Problems on BST:**

- [Second largest in BST](https://www.geeksforgeeks.org/dsa/second-largest-element-in-binary-search-tree-bst/)
- [Sum of k smallest in BST](https://www.geeksforgeeks.org/dsa/sum-k-smallest-elements-bst/)
- [BST keys in given Range](https://www.geeksforgeeks.org/dsa/print-bst-keys-in-given-range-o1-space/)
- [BST to Balanced BST](https://www.geeksforgeeks.org/dsa/convert-normal-bst-balanced-bst/)
- [Check for BST](https://www.geeksforgeeks.org/dsa/a-program-to-check-if-a-binary-tree-is-bst-or-not/)
- [Binary Tree to BST](https://www.geeksforgeeks.org/dsa/binary-tree-to-binary-search-tree-conversion/)
- [Check if array is Inorder of BST](https://www.geeksforgeeks.org/dsa/check-array-represents-inorder-binary-search-tree-not/)
- [Sorted Array to Balanced BST](https://www.geeksforgeeks.org/dsa/sorted-array-to-balanced-bst/)
- [Check Same BSTs without constructing](https://www.geeksforgeeks.org/dsa/check-for-identical-bsts-without-building-the-trees/)
- [BST to Min Heap](https://www.geeksforgeeks.org/dsa/convert-bst-min-heap/)
- [Add all greater values in a BST](https://www.geeksforgeeks.org/dsa/add-greater-values-every-node-given-bst/)
- [Check if two BSTs have same elements](https://www.geeksforgeeks.org/dsa/check-two-bsts-contain-set-elements/)

## **Medium Standard Problems on BST:**

- [BST from Preorder](https://www.geeksforgeeks.org/dsa/construct-bst-from-given-preorder-traversa/)
- [Sorted Linked List to Balanced BST](https://www.geeksforgeeks.org/dsa/sorted-linked-list-to-balanced-bst/)
- [Transform a BST to greater sum tree](https://www.geeksforgeeks.org/dsa/transform-bst-sum-tree/)
- [BST to a Tree with sum of all smaller keys](https://www.geeksforgeeks.org/dsa/bst-tree-sum-smaller-keys/)
- [Construct BST from Level Order](https://www.geeksforgeeks.org/dsa/construct-bst-given-level-order-traversal/)
- [Check if an array can represent Level Order of BST](https://www.geeksforgeeks.org/dsa/check-given-array-can-represent-level-order-traversal-binary-search-tree/)
- [Max Sum with No Two Adjacent in BST](https://www.geeksforgeeks.org/dsa/maximum-sum-nodes-binary-tree-no-two-adjacent/)
- [LCA in a BST](https://www.geeksforgeeks.org/dsa/lowest-common-ancestor-in-a-binary-search-tree/)
- [Distance between two nodes of a BST](https://www.geeksforgeeks.org/dsa/shortest-distance-between-two-nodes-in-bst/)
- [k-th Smallest in BST](https://www.geeksforgeeks.org/dsa/find-k-th-smallest-element-in-bst-order-statistics-in-bst/)
- [Largest BST in a Binary Tree \| Set 2](https://www.geeksforgeeks.org/dsa/largest-bst-binary-tree-set-2/)
- [Remove all leaves from BST](https://www.geeksforgeeks.org/dsa/remove-leaf-nodes-binary-search-tree/)
- [2 sum in BST](https://www.geeksforgeeks.org/dsa/find-pair-given-sum-bst/)
- [Max between two nodes of BST](https://www.geeksforgeeks.org/dsa/maximum-element-two-nodes-bst/)
- [Largest BST Subtree](https://www.geeksforgeeks.org/dsa/find-the-largest-subtree-in-a-tree-that-is-also-a-bst/)
- [2 Sum in a Balanced BST](https://www.geeksforgeeks.org/dsa/find-a-pair-with-given-sum-in-bst/)
- [Two nodes of a BST are swapped, correct it](https://www.geeksforgeeks.org/dsa/fix-two-swapped-nodes-of-bst/)
- [Leaf nodes from Preorder of a BST](https://www.geeksforgeeks.org/dsa/leaf-nodes-preorder-binary-search-treeusing-recursion/)

## **Hard Standard Problems on BST:**

- [Construct all possible BSTs for keys 1 to N](https://www.geeksforgeeks.org/dsa/construct-all-possible-bsts-for-keys-1-to-n/)
- [In-place Convert BST into a Min-Heap](https://www.geeksforgeeks.org/dsa/in-place-convert-bst-into-a-min-heap/)
- [Check given array of size n can represent BST of n levels or not](https://www.geeksforgeeks.org/dsa/check-given-array-of-size-n-can-represent-bst-of-n-levels-or-not/)
- [Merge two BSTs with limited extra space](https://www.geeksforgeeks.org/dsa/merge-two-bsts-with-limited-extra-space/)
- [K’th Largest Element in BST when modification to BST is not allowed](https://www.geeksforgeeks.org/dsa/kth-largest-element-in-bst-when-modification-to-bst-is-not-allowed/)
- [Check if given sorted sub-sequence exists in binary search tree](https://www.geeksforgeeks.org/dsa/check-if-given-sorted-sub-sequence-exists-in-binary-search-tree/)
- [Maximum Unique Element in every subarray of size K](https://www.geeksforgeeks.org/dsa/maximum-unique-element-every-subarray-size-k/)
- [Count pairs from two BSTs whose sum is equal to a given value x](https://www.geeksforgeeks.org/dsa/count-pairs-from-two-bsts-whose-sum-is-equal-to-a-given-value-x/)
- [Find if there is a triplet in a Balanced BST that adds to zero](https://www.geeksforgeeks.org/dsa/find-if-there-is-a-triplet-in-bst-that-adds-to-0/)
- [Replace every element with the least greater element on its right](https://www.geeksforgeeks.org/dsa/replace-every-element-with-the-least-greater-element-on-its-right/)
- [Leaf nodes from Preorder of a Binary Search Tree](https://www.geeksforgeeks.org/dsa/leaf-nodes-preorder-binary-search-tree/)
- [Minimum Possible value of \|ai + aj – k\| for given array and k.](https://www.geeksforgeeks.org/dsa/minimum-possible-value-ai-aj-k-given-array-k/)
- [Special two digit numbers in a Binary Search Tree](https://www.geeksforgeeks.org/dsa/special-two-digit-numbers-in-a-binary-search-tree/)
- [Merge Two Balanced Binary Search Trees](https://www.geeksforgeeks.org/dsa/merge-two-balanced-binary-search-trees/)

**Some Quizzes:**

- [‘Quizzes’ on Binary Search Tree](https://www.geeksforgeeks.org/quizzes/top-mcqs-on-binary-search-tree-bst-data-structure-with-answers/)
- [‘Quizzes’ on Balanced Binary Search Trees](https://www.geeksforgeeks.org/quizzes/top-mcqs-on-balanced-binary-search-trees-with-answers/)

**Quick Links :**

- [‘Practice Problems’ on Binary Search Tree](https://www.geeksforgeeks.org/explore?sortBy=submissions&ref=taocp&page=1&category=Binary%2520Search%2520Tree)
- [Videos on Binary Search Tree](https://www.youtube.com/channel/UC0RhatS1pyxInC00YKjjBqQ/search?query=binary+search+tree)

**Recommended:**

- [Learn Data Structure and Algorithms \| DSA Tutorial](https://www.geeksforgeeks.org/dsa/dsa-tutorial-learn-data-structures-and-algorithms/)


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

HLS playlist request error at URL: https://cdnvideos.geeksforgeeks.org/hls/f89df199e8b739606ee16ab00f115ff1gfg--20210406--copy--f89df199e8b739606ee16ab00f115ff1gfg-BinarySearchTreeBackgroundX2.m3u8.

Beginning of dialog window. Escape will cancel and close the window.

TextColorWhiteBlackRedGreenBlueYellowMagentaCyanTransparencyOpaqueSemi-TransparentBackgroundColorBlackWhiteRedGreenBlueYellowMagentaCyanTransparencyOpaqueSemi-TransparentTransparentWindowColorBlackWhiteRedGreenBlueYellowMagentaCyanTransparencyTransparentSemi-TransparentOpaque

Font Size50%75%100%125%150%175%200%300%400%Text Edge StyleNoneRaisedDepressedUniformDropshadowFont FamilyProportional Sans-SerifMonospace Sans-SerifProportional SerifMonospace SerifCasualScriptSmall Caps

Reset restore all settings to the default valuesDone

Close Modal Dialog

End of dialog window.

Binary Search Tree(Background)

[Visit Course![explore course icon](https://media.geeksforgeeks.org/auth-dashboard-uploads/Vector11.svg)](https://www.geeksforgeeks.org/courses/Data-Structures-With-Python)

![Video Thumbnail](https://media.geeksforgeeks.org/courses/BinarySearchTreeBackground/GeeksforGeeksVideos20250616130211-small.png)

## Binary Search Tree(Background)

![Video Thumbnail](https://media.geeksforgeeks.org/courses/BinarySearchTreeIntroduction/GeeksforGeeksVideos20250616130457-small.png)

## Binary Search Tree(Introduction)

Comment


More info

[H](https://www.geeksforgeeks.org/user/harendrakumar123/)

[harendrakumar123](https://www.geeksforgeeks.org/user/harendrakumar123/)

Follow

21

Improve

Article Tags :

- [DSA](https://www.geeksforgeeks.org/category/dsa/)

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

Like21

![Lightbox](https://www.geeksforgeeks.org/dsa/binary-search-tree-data-structure/)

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