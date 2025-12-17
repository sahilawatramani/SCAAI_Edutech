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

[Open In App](https://geeksforgeeksapp.page.link/?link=https://www.geeksforgeeks.org/tree-traversals-inorder-preorder-and-postorder/?type%3Darticle%26id%3D618&apn=free.programming.programming&isi=1641848816&ibi=org.geeksforgeeks.GeeksforGeeksDev&efr=1)

# Tree Traversal Techniques

Last Updated : 16 Sep, 2025

Comments

Improve

Suggest changes

758 Likes

Like

Report

Tree traversal refers to the process of visiting or accessing each node of a tree exactly once in a specific order. Unlike linear data structures such as arrays, linked lists, or queues (which have only one logical way of traversal), trees offer multiple ways to traverse their nodes.

Tree traversals are broadly classified into two categories:

**Depth-First Traversal (DFT)**

- Explores as far as possible along a branch before exploring the next branch.
- Types: Inorder, Preorder, Postorder

![tree_construction_from_given_inorder_and_preorder_traversals_8](https://media.geeksforgeeks.org/wp-content/uploads/20250913162554418810/tree_construction_from_given_inorder_and_preorder_traversals_8.webp)

**Breadth-First Traversal (BFT)**

- Explores nodes level by level from top to bottom.
- Type: Level Order Traversal.
- The level order traversal of the above tree is 1, 2, 3, 4, 5, 6, and 7.

![tree_traversal_techniques](https://media.geeksforgeeks.org/wp-content/uploads/20250913162631210745/tree_traversal_techniques.webp)

## **Inorder Traversal**

Inorder traversal visits the node in the order: **Left -> Root -> Right**

**Algorithm for Inorder Traversal**

> Inorder(tree )
>
> ● Traverse the left subtree, i.e., call Inorder(left->subtree)
>
> ● Visit the root.
>
> ● Traverse the right subtree, i.e., call Inorder(right->subtree)

![Inorder-Traversal-of-Binary-Tree-1.webp](https://media.geeksforgeeks.org/wp-content/uploads/20250310153932992164/Inorder-Traversal-of-Binary-Tree-1.webp)![Inorder-Traversal-of-Binary-Tree-1.webp](https://media.geeksforgeeks.org/wp-content/uploads/20250310153932992164/Inorder-Traversal-of-Binary-Tree-1.webp)

![Inorder-Traversal-of-Binary-Tree-8.webp](https://media.geeksforgeeks.org/wp-content/uploads/20250311103958166587/Inorder-Traversal-of-Binary-Tree-8.webp)![Inorder-Traversal-of-Binary-Tree-8.webp](https://media.geeksforgeeks.org/wp-content/uploads/20250311103958166587/Inorder-Traversal-of-Binary-Tree-8.webp)

![Inorder-Traversal-of-Binary-Tree-3-.webp](https://media.geeksforgeeks.org/wp-content/uploads/20250310153933776732/Inorder-Traversal-of-Binary-Tree-3-.webp)![Inorder-Traversal-of-Binary-Tree-3-.webp](https://media.geeksforgeeks.org/wp-content/uploads/20250310153933776732/Inorder-Traversal-of-Binary-Tree-3-.webp)

![Inorder-Traversal-of-Binary-Tree-10.webp](https://media.geeksforgeeks.org/wp-content/uploads/20250311103958416787/Inorder-Traversal-of-Binary-Tree-10.webp)![Inorder-Traversal-of-Binary-Tree-10.webp](https://media.geeksforgeeks.org/wp-content/uploads/20250311103958416787/Inorder-Traversal-of-Binary-Tree-10.webp)

![Inorder-Traversal-of-Binary-Tree-5-.webp](https://media.geeksforgeeks.org/wp-content/uploads/20250310153934246402/Inorder-Traversal-of-Binary-Tree-5-.webp)![Inorder-Traversal-of-Binary-Tree-5-.webp](https://media.geeksforgeeks.org/wp-content/uploads/20250310153934246402/Inorder-Traversal-of-Binary-Tree-5-.webp)

![Inorder-Traversal-of-Binary-Tree-6-.webp](https://media.geeksforgeeks.org/wp-content/uploads/20250310153934426883/Inorder-Traversal-of-Binary-Tree-6-.webp)![Inorder-Traversal-of-Binary-Tree-6-.webp](https://media.geeksforgeeks.org/wp-content/uploads/20250310153934426883/Inorder-Traversal-of-Binary-Tree-6-.webp)

PreviousPauseNext1 / 6

**Uses of Inorder Traversal**

- In the case of binary search trees (BST), Inorder traversal gives nodes in non-decreasing order.
- To get nodes of BST in non-increasing order, a variation of Inorder traversal where Inorder traversal is reversed can be used.
- Inorder traversal can be used to evaluate arithmetic expressions stored in expression trees.

> **Also Check:** Refer [Inorder Traversal of Binary Tree](https://www.geeksforgeeks.org/dsa/inorder-traversal-of-binary-tree/) for more

## **Preorder Traversal**

Preorder traversal visits the node in the order: **Root -> Left -> Right**

**Algorithm for Preorder Traversal**

> Preorder(tree)
>
> ● Visit the root.
>
> ● Traverse the left subtree, i.e., call Preorder(left->subtree)
>
> ● Traverse the right subtree, i.e., call Preorder(right->subtree)

![Preorder-Traversal-of-Binary-Tree-1-.webp](https://media.geeksforgeeks.org/wp-content/uploads/20250310154630694049/Preorder-Traversal-of-Binary-Tree-1-.webp)![Preorder-Traversal-of-Binary-Tree-1-.webp](https://media.geeksforgeeks.org/wp-content/uploads/20250310154630694049/Preorder-Traversal-of-Binary-Tree-1-.webp)

![Preorder-Traversal-of-Binary-Tree-2-.webp](https://media.geeksforgeeks.org/wp-content/uploads/20250310154632899819/Preorder-Traversal-of-Binary-Tree-2-.webp)![Preorder-Traversal-of-Binary-Tree-2-.webp](https://media.geeksforgeeks.org/wp-content/uploads/20250310154632899819/Preorder-Traversal-of-Binary-Tree-2-.webp)

![Preorder-Traversal-of-Binary-Tree-3-.webp](https://media.geeksforgeeks.org/wp-content/uploads/20250310154632502335/Preorder-Traversal-of-Binary-Tree-3-.webp)![Preorder-Traversal-of-Binary-Tree-3-.webp](https://media.geeksforgeeks.org/wp-content/uploads/20250310154632502335/Preorder-Traversal-of-Binary-Tree-3-.webp)

![Preorder-Traversal-of-Binary-Tree-4-.webp](https://media.geeksforgeeks.org/wp-content/uploads/20250310154632071474/Preorder-Traversal-of-Binary-Tree-4-.webp)![Preorder-Traversal-of-Binary-Tree-4-.webp](https://media.geeksforgeeks.org/wp-content/uploads/20250310154632071474/Preorder-Traversal-of-Binary-Tree-4-.webp)

![Preorder-Traversal-of-Binary-Tree-5-.webp](https://media.geeksforgeeks.org/wp-content/uploads/20250310154631667836/Preorder-Traversal-of-Binary-Tree-5-.webp)![Preorder-Traversal-of-Binary-Tree-5-.webp](https://media.geeksforgeeks.org/wp-content/uploads/20250310154631667836/Preorder-Traversal-of-Binary-Tree-5-.webp)

![Preorder-Traversal-of-Binary-Tree-6-.webp](https://media.geeksforgeeks.org/wp-content/uploads/20250310154631182997/Preorder-Traversal-of-Binary-Tree-6-.webp)![Preorder-Traversal-of-Binary-Tree-6-.webp](https://media.geeksforgeeks.org/wp-content/uploads/20250310154631182997/Preorder-Traversal-of-Binary-Tree-6-.webp)

PreviousPauseNext1 / 6

**Uses of Preorder Traversal**

- Preorder traversal is used to create a copy of the tree.
- Preorder traversal is also used to get prefix expressions on an expression tree.

> **Also Check:** Refer [Preorder Traversal of Binary Tree](https://www.geeksforgeeks.org/dsa/preorder-traversal-of-binary-tree/) for more

## **Postorder Traversal**

Postorder traversal visits the node in the order: **Left -> Right -> Root**

**Algorithm for Postorder Traversal:**

> Postorder(tree)
>
> ●Traverse the left subtree, i.e., call Postorder(left->subtree)
>
> ● Traverse the right subtree, i.e., call Postorder(right->subtree)
>
> ● Visit the root

![Postorder-Traversal-of-Binary-Tree-1-.webp](https://media.geeksforgeeks.org/wp-content/uploads/20250310154150849148/Postorder-Traversal-of-Binary-Tree-1-.webp)![Postorder-Traversal-of-Binary-Tree-1-.webp](https://media.geeksforgeeks.org/wp-content/uploads/20250310154150849148/Postorder-Traversal-of-Binary-Tree-1-.webp)

![Postorder-Traversal-of-Binary-Tree-2-.webp](https://media.geeksforgeeks.org/wp-content/uploads/20250310154151367864/Postorder-Traversal-of-Binary-Tree-2-.webp)![Postorder-Traversal-of-Binary-Tree-2-.webp](https://media.geeksforgeeks.org/wp-content/uploads/20250310154151367864/Postorder-Traversal-of-Binary-Tree-2-.webp)

![Postorder-Traversal-of-Binary-Tree-3-.webp](https://media.geeksforgeeks.org/wp-content/uploads/20250310154151614462/Postorder-Traversal-of-Binary-Tree-3-.webp)![Postorder-Traversal-of-Binary-Tree-3-.webp](https://media.geeksforgeeks.org/wp-content/uploads/20250310154151614462/Postorder-Traversal-of-Binary-Tree-3-.webp)

![Postorder-Traversal-of-Binary-Tree-4-.webp](https://media.geeksforgeeks.org/wp-content/uploads/20250310154151807451/Postorder-Traversal-of-Binary-Tree-4-.webp)![Postorder-Traversal-of-Binary-Tree-4-.webp](https://media.geeksforgeeks.org/wp-content/uploads/20250310154151807451/Postorder-Traversal-of-Binary-Tree-4-.webp)

![Postorder-Traversal-of-Binary-Tree-5-.webp](https://media.geeksforgeeks.org/wp-content/uploads/20250310154152102563/Postorder-Traversal-of-Binary-Tree-5-.webp)![Postorder-Traversal-of-Binary-Tree-5-.webp](https://media.geeksforgeeks.org/wp-content/uploads/20250310154152102563/Postorder-Traversal-of-Binary-Tree-5-.webp)

![Postorder-Traversal-of-Binary-Tree-6-.webp](https://media.geeksforgeeks.org/wp-content/uploads/20250310154152327501/Postorder-Traversal-of-Binary-Tree-6-.webp)![Postorder-Traversal-of-Binary-Tree-6-.webp](https://media.geeksforgeeks.org/wp-content/uploads/20250310154152327501/Postorder-Traversal-of-Binary-Tree-6-.webp)

PreviousPauseNext1 / 6

**Uses of Postorder Traversal**

- Postorder traversal is used to delete the tree.
- Postorder traversal is also useful to get the postfix expression of an expression tree.
- Postorder traversal can help in garbage collection algorithms, particularly in systems where manual memory management is used.

> **Also Check**: Refer [Postorder Traversal of Binary Tree](https://www.geeksforgeeks.org/dsa/postorder-traversal-of-binary-tree/) for more

## Level Order Traversal

Level Order Traversal visits all nodes present in the same level completely before visiting the next level.

![Level-Order-Traversal-01-.webp](https://media.geeksforgeeks.org/wp-content/uploads/20250310155917296023/Level-Order-Traversal-01-.webp)![Level-Order-Traversal-01-.webp](https://media.geeksforgeeks.org/wp-content/uploads/20250310155917296023/Level-Order-Traversal-01-.webp)

![Level-Order-Traversal-2-.webp](https://media.geeksforgeeks.org/wp-content/uploads/20250310155917074025/Level-Order-Traversal-2-.webp)![Level-Order-Traversal-2-.webp](https://media.geeksforgeeks.org/wp-content/uploads/20250310155917074025/Level-Order-Traversal-2-.webp)

![Level-Order-Traversal-3-.webp](https://media.geeksforgeeks.org/wp-content/uploads/20250310155916873831/Level-Order-Traversal-3-.webp)![Level-Order-Traversal-3-.webp](https://media.geeksforgeeks.org/wp-content/uploads/20250310155916873831/Level-Order-Traversal-3-.webp)

![Level-Order-Traversal-4-.webp](https://media.geeksforgeeks.org/wp-content/uploads/20250310155916483553/Level-Order-Traversal-4-.webp)![Level-Order-Traversal-4-.webp](https://media.geeksforgeeks.org/wp-content/uploads/20250310155916483553/Level-Order-Traversal-4-.webp)

![Level-Order-Traversal-5-.webp](https://media.geeksforgeeks.org/wp-content/uploads/20250310155916064920/Level-Order-Traversal-5-.webp)![Level-Order-Traversal-5-.webp](https://media.geeksforgeeks.org/wp-content/uploads/20250310155916064920/Level-Order-Traversal-5-.webp)

![Level-Order-Traversal-6-.webp](https://media.geeksforgeeks.org/wp-content/uploads/20250310155915682892/Level-Order-Traversal-6-.webp)![Level-Order-Traversal-6-.webp](https://media.geeksforgeeks.org/wp-content/uploads/20250310155915682892/Level-Order-Traversal-6-.webp)

![Level-Order-Traversal-7.webp](https://media.geeksforgeeks.org/wp-content/uploads/20250310155915491211/Level-Order-Traversal-7.webp)![Level-Order-Traversal-7.webp](https://media.geeksforgeeks.org/wp-content/uploads/20250310155915491211/Level-Order-Traversal-7.webp)

![Level-Order-Traversal-8-.webp](https://media.geeksforgeeks.org/wp-content/uploads/20250310155914939286/Level-Order-Traversal-8-.webp)![Level-Order-Traversal-8-.webp](https://media.geeksforgeeks.org/wp-content/uploads/20250310155914939286/Level-Order-Traversal-8-.webp)

PreviousPauseNext1 / 8

**Algorithm for Level Order Traversal**

> LevelOrder(tree)
>
> ● Create an empty queue Q
>
> ● Enqueue the root node of the tree to Q
>
> ● Loop while Q is not empty
>
> ○Dequeue a node from Q and visit it
>
> ○ Enqueue the left child of the dequeued node if it exists
>
> ○ Enqueue the right child of the dequeued node if it exists .

**Uses of Level Traversal**

1. Level-wise node processing, like finding maximum/minimum at each level.
2. Tree serialization/deserialization for efficient storage and reconstruction.
3. Solving problems like calculating the "maximum width of a tree" by processing nodes level by level.

> **Also Check**: Refer [Level Order Traversal (Breadth First Search or BFS) of Binary Tree](https://www.geeksforgeeks.org/dsa/level-order-tree-traversal/) for more

## Other Tree Traversals

1. Boundary Traversal
2. Diagonal Traversal

### 1\. Boundary Traversal

**Boundary Traversal** of a Tree includes

- left boundary (nodes on left excluding leaf nodes)
- leaves (consist of only the leaf nodes)
- right boundary (nodes on right excluding leaf nodes)

![boundary-traversal](https://media.geeksforgeeks.org/wp-content/uploads/20250709160204302308/boundary-traversal.png)

> **Also Check:** Refer [Boundary Traversal of binary tree](https://www.geeksforgeeks.org/dsa/boundary-traversal-of-binary-tree/) for more

### 2\. Diagonal Traversal

In the Diagonal Traversal of a Tree, all the nodes in a single diagonal will be printed one by one.

![Diagonal-Traversal-of-binary-tree](https://media.geeksforgeeks.org/wp-content/uploads/20240926143924/Diagonal-Traversal-of-binary-tree.webp)

> **Also Check:** Refer [Diagonal Traversal of Binary Tree](https://www.geeksforgeeks.org/dsa/diagonal-traversal-of-binary-tree/) for more

### Related Articles

- [Construct Tree from given Inorder and Preorder traversals](https://www.geeksforgeeks.org/dsa/construct-tree-from-given-inorder-and-preorder-traversal/)
- [DSA Tutorial](https://www.geeksforgeeks.org/dsa/dsa-tutorial-learn-data-structures-and-algorithms/)
- [Tree Coding Problems for Interviews](https://www.geeksforgeeks.org/dsa/top-50-tree-coding-problems-for-interviews/)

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

HLS playlist request error at URL: https://videos.geeksforgeeks.org/7dde8e14688019fcce1d419226fb609egfg-TreeTraversal20240924121424/video.m3u8.

Beginning of dialog window. Escape will cancel and close the window.

TextColorWhiteBlackRedGreenBlueYellowMagentaCyanTransparencyOpaqueSemi-TransparentBackgroundColorBlackWhiteRedGreenBlueYellowMagentaCyanTransparencyOpaqueSemi-TransparentTransparentWindowColorBlackWhiteRedGreenBlueYellowMagentaCyanTransparencyTransparentSemi-TransparentOpaque

Font Size50%75%100%125%150%175%200%300%400%Text Edge StyleNoneRaisedDepressedUniformDropshadowFont FamilyProportional Sans-SerifMonospace Sans-SerifProportional SerifMonospace SerifCasualScriptSmall Caps

Reset restore all settings to the default valuesDone

Close Modal Dialog

End of dialog window.

Tree Traversal

[Visit Course![explore course icon](https://media.geeksforgeeks.org/auth-dashboard-uploads/Vector11.svg)](https://www.geeksforgeeks.org/courses/Data-Structures-With-Python)

![Video Thumbnail](https://media.geeksforgeeks.org/geeksforgeeks/TreeTraversal/TreeTraversal20240924121421-small.png)

## Tree Traversal

![Video Thumbnail](https://media.geeksforgeeks.org/geeksforgeeks/InorderTraversalofBinaryTree/InorderTraversalofBinaryTree20240816172905-small.png)

## Inorder Traversal of Binary Tree

![Video Thumbnail](https://media.geeksforgeeks.org/geeksforgeeks/PreOrderTraversalinPython/PreOrderTraversalinPython20240924120701-small.png)

## Pre Order Traversal in Python

![Video Thumbnail](https://media.geeksforgeeks.org/geeksforgeeks/PostorderTraversalinPython/PostorderTraversalinPython20240924120826-small.png)

## Postorder Traversal in Python

Comment


More info

[K](https://www.geeksforgeeks.org/user/kartik/)

[kartik](https://www.geeksforgeeks.org/user/kartik/)

Follow

758

Improve

Article Tags :

- [Tree](https://www.geeksforgeeks.org/category/dsa/data-structures/tree/)
- [DSA](https://www.geeksforgeeks.org/category/dsa/)
- [Trees](https://www.geeksforgeeks.org/tag/tree/)
- [Inorder Traversal](https://www.geeksforgeeks.org/tag/inorder-traversal/)
- [Preorder Traversal](https://www.geeksforgeeks.org/tag/preorder-traversal/)
- [PostOrder Traversal](https://www.geeksforgeeks.org/tag/postorder-traversal/)
- [Snapdeal](https://www.geeksforgeeks.org/tag/snapdeal/)
- [tree-traversal](https://www.geeksforgeeks.org/tag/tree-traversal/)
- [Tutorials](https://www.geeksforgeeks.org/tag/tutorials/)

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

Like758

![Lightbox](https://www.geeksforgeeks.org/dsa/tree-traversals-inorder-preorder-and-postorder/)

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