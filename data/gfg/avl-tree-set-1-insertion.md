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

[Open In App](https://geeksforgeeksapp.page.link/?link=https://www.geeksforgeeks.org/insertion-in-an-avl-tree/?type%3Darticle%26id%3D17679&apn=free.programming.programming&isi=1641848816&ibi=org.geeksforgeeks.GeeksforGeeksDev&efr=1)

# Insertion in an AVL Tree

Last Updated : 23 Jul, 2025

Comments

Improve

Suggest changes

364 Likes

Like

Report

[AVL tree](https://www.geeksforgeeks.org/dsa/introduction-to-avl-tree/) is a self-balancing Binary Search Tree ( **BST**) where the difference between heights of left and right subtrees cannot be more than **one** for all nodes.

Insertion in an AVL Tree follows the same basic rules as in a Binary Search Tree (BST):

- A new key is placed in its correct position based on BST rules (left < node < right).

However, after the insertion, the **balance factor** of each node is checked during the path back up to the root. If any node becomes **unbalanced** (i.e., its balance factor becomes less than -1 or greater than +1), a **rotation** is required to restore the AVL property.

In an AVL Tree, rotations are used to **maintain balance** after insertion or deletion of nodes. The **balance factor** must be between `-1` and `1` for all nodes. When this balance is violated, one of the following four types of rotations is applied:

![right_left_rotation_27.webp](https://media.geeksforgeeks.org/wp-content/uploads/20250620181711942302/right_left_rotation_27.webp)![right_left_rotation_27.webp](https://media.geeksforgeeks.org/wp-content/uploads/20250620181711942302/right_left_rotation_27.webp)

![right_left_rotation_28.webp](https://media.geeksforgeeks.org/wp-content/uploads/20250620181712112045/right_left_rotation_28.webp)![right_left_rotation_28.webp](https://media.geeksforgeeks.org/wp-content/uploads/20250620181712112045/right_left_rotation_28.webp)

![right_left_rotation_29.webp](https://media.geeksforgeeks.org/wp-content/uploads/20250620181712242768/right_left_rotation_29.webp)![right_left_rotation_29.webp](https://media.geeksforgeeks.org/wp-content/uploads/20250620181712242768/right_left_rotation_29.webp)

![right_left_rotation_30.webp](https://media.geeksforgeeks.org/wp-content/uploads/20250620181712379181/right_left_rotation_30.webp)![right_left_rotation_30.webp](https://media.geeksforgeeks.org/wp-content/uploads/20250620181712379181/right_left_rotation_30.webp)

PreviousPauseNext1 / 4

### Example of AVL Tree:

![insert-ava1](https://media.geeksforgeeks.org/wp-content/uploads/20250618170510456941/insert-ava1.webp)

The above tree is AVL tree because the differences between the heights of left and right subtrees for every node are lies in the range -1 to +1.

### Example of a Tree that is **NOT** an AVL Tree:

![Example-of-an-AVL-Tree_-2](https://media.geeksforgeeks.org/wp-content/uploads/20250618170546650095/Example-of-an-AVL-Tree_-2.webp)

The above tree is not an AVL tree because the differences between the heights of the left and right subtrees for 8 and 12 are greater than 1.

**Why AVL Trees?** Most of the BST operations (e.g., search, max, min, insert, delete, floor and ceiling) take **O(h)** time where **h** is the height of the BST. The cost of these operations may become **O(n)** for a **skewed Binary tree**. If we make sure that the height of the tree remains **O(log(n))** after every insertion and deletion, then we can guarantee an upper bound of **O(log(n))** for all these operations. The height of an AVL tree is always **O(log(n))** where **n** is the number of nodes in the tree.

### Insertion in AVL Tree:

To make sure that the given tree remains AVL after every insertion, we must augment the standard BST insert operation to perform some re-balancing.  Following are two basic operations that can be performed to balance a BST without violating the BST property (keys(left) < key(root) < keys(right)).

- Left Rotation
- Right Rotation

![Deletion-in-an-AVL-Tree_](https://media.geeksforgeeks.org/wp-content/uploads/20250618170734368194/Deletion-in-an-AVL-Tree_.webp)keys(T1) < key(x) < keys(T2) < key(y) < keys(T3)

### **Illustration of Insertion at AVL Tree:**

![right_left_rotation_3.webp](https://media.geeksforgeeks.org/wp-content/uploads/20250619151544252012/right_left_rotation_3.webp)![right_left_rotation_3.webp](https://media.geeksforgeeks.org/wp-content/uploads/20250619151544252012/right_left_rotation_3.webp)

![right_left_rotation_4.webp](https://media.geeksforgeeks.org/wp-content/uploads/20250619151543770699/right_left_rotation_4.webp)![right_left_rotation_4.webp](https://media.geeksforgeeks.org/wp-content/uploads/20250619151543770699/right_left_rotation_4.webp)

![right_left_rotation_5.webp](https://media.geeksforgeeks.org/wp-content/uploads/20250619151544048725/right_left_rotation_5.webp)![right_left_rotation_5.webp](https://media.geeksforgeeks.org/wp-content/uploads/20250619151544048725/right_left_rotation_5.webp)

![right_left_rotation_6.webp](https://media.geeksforgeeks.org/wp-content/uploads/20250619151543413033/right_left_rotation_6.webp)![right_left_rotation_6.webp](https://media.geeksforgeeks.org/wp-content/uploads/20250619151543413033/right_left_rotation_6.webp)

![right_left_rotation_7.webp](https://media.geeksforgeeks.org/wp-content/uploads/20250619151543545463/right_left_rotation_7.webp)![right_left_rotation_7.webp](https://media.geeksforgeeks.org/wp-content/uploads/20250619151543545463/right_left_rotation_7.webp)

![right_left_rotation_8.webp](https://media.geeksforgeeks.org/wp-content/uploads/20250619151542800543/right_left_rotation_8.webp)![right_left_rotation_8.webp](https://media.geeksforgeeks.org/wp-content/uploads/20250619151542800543/right_left_rotation_8.webp)

![right_left_rotation_9.webp](https://media.geeksforgeeks.org/wp-content/uploads/20250619151542960911/right_left_rotation_9.webp)![right_left_rotation_9.webp](https://media.geeksforgeeks.org/wp-content/uploads/20250619151542960911/right_left_rotation_9.webp)

![right_left_rotation_10.webp](https://media.geeksforgeeks.org/wp-content/uploads/20250619151543123733/right_left_rotation_10.webp)![right_left_rotation_10.webp](https://media.geeksforgeeks.org/wp-content/uploads/20250619151543123733/right_left_rotation_10.webp)

![right_left_rotation_11.webp](https://media.geeksforgeeks.org/wp-content/uploads/20250619151543252555/right_left_rotation_11.webp)![right_left_rotation_11.webp](https://media.geeksforgeeks.org/wp-content/uploads/20250619151543252555/right_left_rotation_11.webp)

![right_left_rotation_12.webp](https://media.geeksforgeeks.org/wp-content/uploads/20250619151248438868/right_left_rotation_12.webp)![right_left_rotation_12.webp](https://media.geeksforgeeks.org/wp-content/uploads/20250619151248438868/right_left_rotation_12.webp)

![right_left_rotation_14.webp](https://media.geeksforgeeks.org/wp-content/uploads/20250619151248573987/right_left_rotation_14.webp)![right_left_rotation_14.webp](https://media.geeksforgeeks.org/wp-content/uploads/20250619151248573987/right_left_rotation_14.webp)

![right_left_rotation_13.webp](https://media.geeksforgeeks.org/wp-content/uploads/20250619151248707239/right_left_rotation_13.webp)![right_left_rotation_13.webp](https://media.geeksforgeeks.org/wp-content/uploads/20250619151248707239/right_left_rotation_13.webp)

PreviousPauseNext1 / 12

**Approach:** The idea is to use recursive BST insert, after insertion, we get pointers to all ancestors one by one in a bottom-up manner. So we don't need a parent pointer to travel up. The recursive code itself travels up and visits all the ancestors of the newly inserted node.

Follow the steps mentioned below to implement the idea:

- Perform the normal [BST insertion.](https://www.geeksforgeeks.org/dsa/binary-search-tree-set-1-search-and-insertion/)
- The current node must be one of the ancestors of the newly inserted node. Update the **height** of the current node.
- Get the balance factor(left subtree height - right subtree height) of the current node.
- If the balance factor is greater than **1,** then the current node is unbalanced and we are either in the **Left Left case** or **left Right case**. To check whether it is **left left case** or not, compare the newly inserted key with the key in the **left subtree root**.
- If the balance factor is less than **-1**, then the current node is unbalanced and we are either in the Right Right case or Right-Left case. To check whether it is the Right Right case or not, compare the newly inserted key with the key in the right subtree root.

Below is the implementation of the above approach:

[Try it on GfG Practice \\
\\
![redirect icon](https://media.geeksforgeeks.org/auth-dashboard-uploads/Group-arrow.svg)](https://www.geeksforgeeks.org/problems/avl-tree-insertion/1)

Loading Playground...

C++14`
`

```
// C++ program to insert a node in AVL tree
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
// An AVL tree node
```

```
struct Node {
```

```
    int key;
```

```
    Node *left;
```

```
    Node *right;
```

```
    int height;
```

```
​
```

```
    Node(int k) {
```

```
        key = k;
```

```
        left = nullptr;
```

```
        right = nullptr;
```

```
        height = 1;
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
// A utility function to
```

```
// get the height of the tree
```

```
int height(Node *N) {
```

```
    if (N == nullptr)
```

```
        return 0;
```

```
    return N->height;
```

```
}
```

```
​
```

```
// A utility function to right
```

```
// rotate subtree rooted with y
```

```
Node *rightRotate(Node *y) {
```

```
    Node *x = y->left;
```

```
    Node *T2 = x->right;
```

```
​
```

```
    // Perform rotation
```

```
    x->right = y;
```

```
    y->left = T2;
```

```
​
```

```
    // Update heights
```

```
    y->height = 1 + max(height(y->left),
```

```
                    height(y->right));
```

```
    x->height = 1 + max(height(x->left),
```

```
                        height(x->right));
```

```
​
```

```
    // Return new root
```

```
    return x;
```

```
}
```

```
​
```

```
// A utility function to left rotate
```

```
// subtree rooted with x
```

```
Node *leftRotate(Node *x) {
```

```
    Node *y = x->right;
```

```
    Node *T2 = y->left;
```

```
​
```

```
    // Perform rotation
```

```
    y->left = x;
```

```
    x->right = T2;
```

```
​
```

```
    // Update heights
```

```
    x->height = 1 + max(height(x->left),
```

```
                        height(x->right));
```

```
    y->height = 1 + max(height(y->left),
```

```
                        height(y->right));
```

```
​
```

```
    // Return new root
```

```
    return y;
```

```
}
```

```
​
```

```
// Get balance factor of node N
```

```
int getBalance(Node *N) {
```

```
    if (N == nullptr)
```

```
        return 0;
```

```
    return height(N->left) - height(N->right);
```

```
}
```

```
​
```

```
// Recursive function to insert a key in
```

```
// the subtree rooted with node
```

```
Node* insert(Node* node, int key) {
```

```

```

```
    // Perform the normal BST insertion
```

```
    if (node == nullptr)
```

```
        return new Node(key);
```

```
​
```

```
    if (key < node->key)
```

```
        node->left = insert(node->left, key);
```

```
    else if (key > node->key)
```

```
        node->right = insert(node->right, key);
```

```
    else // Equal keys are not allowed in BST
```

```
        return node;
```

```
​
```

```
    // Update height of this ancestor node
```

```
    node->height = 1 + max(height(node->left),
```

```
                           height(node->right));
```

```
​
```

```
    // Get the balance factor of this ancestor node
```

```
    int balance = getBalance(node);
```

```
​
```

```
    // If this node becomes unbalanced,
```

```
    // then there are 4 cases
```

```
​
```

```
    // Left Left Case
```

```
    if (balance > 1 && key < node->left->key)
```

```
        return rightRotate(node);
```

```
​
```

```
    // Right Right Case
```

```
    if (balance < -1 && key > node->right->key)
```

```
        return leftRotate(node);
```

```
​
```

```
    // Left Right Case
```

```
    if (balance > 1 && key > node->left->key) {
```

```
        node->left = leftRotate(node->left);
```

```
        return rightRotate(node);
```

```
    }
```

```
​
```

```
    // Right Left Case
```

```
    if (balance < -1 && key < node->right->key) {
```

```
        node->right = rightRotate(node->right);
```

```
        return leftRotate(node);
```

```
    }
```

```
​
```

```
    // Return the (unchanged) node pointer
```

```
    return node;
```

```
}
```

```
​
```

```
// A utility function to print
```

```
// preorder traversal of the tree
```

```
void preOrder(Node *root) {
```

```
    if (root != nullptr) {
```

```
        cout << root->key << " ";
```

```
        preOrder(root->left);
```

```
        preOrder(root->right);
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
// Driver Code
```

```
int main() {
```

```
    Node *root = nullptr;
```

```

```

```
    // Constructing tree given in the above figure
```

```
    root = insert(root, 10);
```

```
    root = insert(root, 20);
```

```
    root = insert(root, 30);
```

```
    root = insert(root, 40);
```

```
    root = insert(root, 50);
```

```
    root = insert(root, 25);
```

```

```

```
    /* The constructed AVL Tree would be
```

```
              30
```

```
            /   \
```

```
          20     40
```

```
         /  \      \
```

```
       10   25     50
```

```
    */
```

```

```

```
    // Preorder traversal
```

```
    preOrder(root);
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
30 20 10 25 40 50
```

**Time Complexity:** O(logn), for Insertion

**Auxiliary Space:** O(logn), for recursion call stack as we have written a recursive method to insert

> The rotation operations (left and right rotate) take constant time as only a few pointers are being changed there. Updating the height and getting the balance factor also takes constant time. So the time complexity of the AVL insert remains the same as the BST insert which is O(h) where h is the height of the tree. Since the AVL tree is balanced, the height is O(logn). So time complexity of AVL insert is O(logn).

### **Comparison with Red Black Tree:**

The AVL tree and other self-balancing search trees like Red Black are useful to get all basic operations done in O(logn) time. The AVL trees are more balanced compared to Red-Black Trees, but they may cause more rotations during insertion and deletion. So if your application involves many frequent insertions and deletions, then Red Black trees should be preferred. And if the insertions and deletions are less frequent and search is the more frequent operation, then the AVL tree should be preferred over [Red Black Tree](https://www.geeksforgeeks.org/dsa/introduction-to-red-black-tree/).

[AVL Tree \| Set 2 (Deletion)](https://www.geeksforgeeks.org/dsa/deletion-in-an-avl-tree/)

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

HLS playlist request error at URL: https://videos.geeksforgeeks.org/7d2965b0a46108f8f31d1d2922a934f3gfg-AVLTreeInsertion2024082311570820250110132749/video.m3u8.

Beginning of dialog window. Escape will cancel and close the window.

TextColorWhiteBlackRedGreenBlueYellowMagentaCyanTransparencyOpaqueSemi-TransparentBackgroundColorBlackWhiteRedGreenBlueYellowMagentaCyanTransparencyOpaqueSemi-TransparentTransparentWindowColorBlackWhiteRedGreenBlueYellowMagentaCyanTransparencyTransparentSemi-TransparentOpaque

Font Size50%75%100%125%150%175%200%300%400%Text Edge StyleNoneRaisedDepressedUniformDropshadowFont FamilyProportional Sans-SerifMonospace Sans-SerifProportional SerifMonospace SerifCasualScriptSmall Caps

Reset restore all settings to the default valuesDone

Close Modal Dialog

End of dialog window.

AVL Tree Data Structure

[Visit Course![explore course icon](https://media.geeksforgeeks.org/auth-dashboard-uploads/Vector11.svg)](https://www.geeksforgeeks.org/courses/Data-Structures-With-Python)

Comment


More info

[K](https://www.geeksforgeeks.org/user/kartik/)

[kartik](https://www.geeksforgeeks.org/user/kartik/)

Follow

364

Improve

Article Tags :

- [Tree](https://www.geeksforgeeks.org/category/dsa/data-structures/tree/)
- [Binary Search Tree](https://www.geeksforgeeks.org/category/dsa/data-structures/binary-search-tree/)
- [Advanced Data Structure](https://www.geeksforgeeks.org/category/dsa/advanced-data-structure/)
- [DSA](https://www.geeksforgeeks.org/category/dsa/)
- [Amazon](https://www.geeksforgeeks.org/tag/amazon/)
- [Morgan Stanley](https://www.geeksforgeeks.org/tag/morgan-stanley/)
- [Oracle](https://www.geeksforgeeks.org/tag/oracle/)
- [Snapdeal](https://www.geeksforgeeks.org/tag/snapdeal/)
- [Informatica](https://www.geeksforgeeks.org/tag/informatica/)
- [MakeMyTrip](https://www.geeksforgeeks.org/tag/makemytrip/)
- [Citicorp](https://www.geeksforgeeks.org/tag/citicorp/)
- [Oxigen Wallet](https://www.geeksforgeeks.org/tag/oxigen-wallet/)
- [AVL-Tree](https://www.geeksforgeeks.org/tag/avl-tree/)
- [Self-Balancing-BST](https://www.geeksforgeeks.org/tag/self-balancing-bst/)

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

Like364

![Lightbox](https://www.geeksforgeeks.org/dsa/insertion-in-an-avl-tree/)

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