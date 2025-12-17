- [DSA](https://www.geeksforgeeks.org/dsa/dsa-tutorial-learn-data-structures-and-algorithms/)
- [Interview Problems on Queue](https://www.geeksforgeeks.org/dsa/top-50-problems-on-queue-data-structure-asked-in-sde-interviews/)
- [Practice Queue](https://www.geeksforgeeks.org/explore?page=1&category=Queue&sortBy=submissions)
- [MCQs on Queue](https://www.geeksforgeeks.org/quizzes/top-mcqs-on-queue-data-structure-with-answers/)
- [Queue Tutorial](https://www.geeksforgeeks.org/dsa/introduction-to-queue-data-structure-and-algorithm-tutorials/)
- [Operations](https://www.geeksforgeeks.org/dsa/basic-operations-for-queue-in-data-structure/)
- [Applications](https://www.geeksforgeeks.org/dsa/applications-of-queue-data-structure/)
- [Implementation](https://www.geeksforgeeks.org/dsa/introduction-and-array-implementation-of-queue/)
- [Stack vs Queue](https://www.geeksforgeeks.org/dsa/difference-between-stack-and-queue-data-structures/)
- [Types of Queue](https://www.geeksforgeeks.org/dsa/different-types-of-queues-and-its-applications/)
- [Circular Queue](https://www.geeksforgeeks.org/dsa/introduction-to-circular-queue/)
- [Deque](https://www.geeksforgeeks.org/dsa/deque-set-1-introduction-applications/)
- [Priority Queue](https://www.geeksforgeeks.org/dsa/priority-queue-set-1-introduction/)
- [Stack using Queue](https://www.geeksforgeeks.org/dsa/implement-a-stack-using-single-queue/)
- [Advantages & Disadvantages](https://www.geeksforgeeks.org/dsa/applications-advantages-and-disadvantages-of-queue/)

Sign In

▲

[Open In App](https://geeksforgeeksapp.page.link/?link=https://www.geeksforgeeks.org/huffman-coding-greedy-algo-3/?type%3Darticle%26id%3D26851&apn=free.programming.programming&isi=1641848816&ibi=org.geeksforgeeks.GeeksforGeeksDev&efr=1)

# Huffman Coding \| Greedy Algo-3

Last Updated : 23 Jul, 2025

Comments

Improve

Suggest changes

347 Likes

Like

Report

Huffman coding is a lossless data compression algorithm. The idea is to assign variable-length codes to input characters, lengths of the assigned codes are based on the frequencies of corresponding characters.

The variable-length codes assigned to input characters are [Prefix Codes](https://en.wikipedia.org/wiki/Prefix_code), means the codes (bit sequences) are assigned in such a way that the code assigned to one character is not the prefix of code assigned to any other character. This is how Huffman Coding makes sure that there is no ambiguity when decoding the generated bitstream.

Let us understand prefix codes with a counter example. Let there be four characters a, b, c and d, and their corresponding variable length codes be 00, 01, 0 and 1. This coding leads to ambiguity because code assigned to c is the prefix of codes assigned to a and b. If the compressed bit stream is 0001, the de-compressed output may be "cccd" or "ccb" or "acd" or "ab".

There are mainly two major parts in Huffman Coding

1. Build a Huffman Tree from input characters.
2. Traverse the Huffman Tree and assign codes to characters.

### Algorithm:

The method which is used to construct optimal prefix code is called **Huffman coding**. This algorithm builds a tree in bottom up manner using a priority queue (or heap)

_**Steps to build Huffman Tree**_

Input is an array of unique characters along with their frequency of occurrences and output is Huffman Tree.

1. Create a leaf node for each unique character and build a min heap of all leaf nodes (Min Heap is used as a priority queue. The value of frequency field is used to compare two nodes in min heap. Initially, the least frequent character is at root)
2. Extract two nodes with the minimum frequency from the min heap.
3. Create a new internal node with a frequency equal to the sum of the two nodes frequencies. Make the first extracted node as its left child and the other extracted node as its right child. Add this node to the min heap.
4. Repeat steps#2 and #3 until the heap contains only one node. The remaining node is the root node and the tree is complete.

Let us understand the algorithm with an example:

> character Frequency
>
> a 5
>
> b 9
>
> c 12
>
> d 13
>
> e 16
>
> f 45

[Try it on GfG Practice \\
\\
![redirect icon](https://media.geeksforgeeks.org/auth-dashboard-uploads/Group-arrow.svg)](https://www.geeksforgeeks.org/problems/huffman-encoding3345/1)

**Step 1.** Build a min heap that contains 6 nodes where each node represents root of a tree with single node.

**Step 2** Extract two minimum frequency nodes from min heap. Add a new internal node with frequency 5 + 9 = 14.

![Illustration of step 2](https://media.geeksforgeeks.org/wp-content/uploads/20220906180150/1.png)Illustration of step 2

Now min heap contains 5 nodes where 4 nodes are roots of trees with single element each, and one heap node is root of tree with 3 elements

> character Frequency
>
> c 12
>
> d 13
>
> Internal Node 14
>
> e 16
>
> f 45

**Step 3:** Extract two minimum frequency nodes from heap. Add a new internal node with frequency 12 + 13 = 25

![Illustration of step 3](https://media.geeksforgeeks.org/wp-content/uploads/20220906180227/2.png)Illustration of step 3

Now min heap contains 4 nodes where 2 nodes are roots of trees with single element each, and two heap nodes are root of tree with more than one nodes

> character Frequency
>
> Internal Node 14
>
> e 16
>
> Internal Node 25
>
> f 45

**Step 4:** Extract two minimum frequency nodes. Add a new internal node with frequency 14 + 16 = 30

![Illustration of step 4](https://media.geeksforgeeks.org/wp-content/uploads/20220906180302/3.png)Illustration of step 4

Now min heap contains 3 nodes.

> character Frequency
>
> Internal Node 25
>
> Internal Node 30
>
> f 45

**Step 5:** Extract two minimum frequency nodes. Add a new internal node with frequency 25 + 30 = 55

![Illustration of step 5](https://media.geeksforgeeks.org/wp-content/uploads/20230117162332/4.png)Illustration of step 5

Now min heap contains 2 nodes.

> character Frequency
>
> f 45
>
> Internal Node 55

**Step 6:** Extract two minimum frequency nodes. Add a new internal node with frequency 45 + 55 = 100

![Illustration of step 6](https://media.geeksforgeeks.org/wp-content/uploads/20220906180416/5.png)Illustration of step 6

Now min heap contains only one node.

> character Frequency
>
> Internal Node 100

Since the heap contains only one node, the algorithm stops here.

_**Steps to print codes from Huffman Tree:**_

Traverse the tree formed starting from the root. Maintain an auxiliary array. While moving to the left child, write 0 to the array. While moving to the right child, write 1 to the array. Print the array when a leaf node is encountered.

![Steps to print code from HuffmanTree](https://media.geeksforgeeks.org/wp-content/uploads/20220906180456/6.png)Steps to print code from HuffmanTree

The codes are as follows:

> character code-word
>
> f 0
>
> c 100
>
> d 101
>
> a 1100
>
> b 1101
>
> e 111

Below is the implementation of above approach:

Loading Playground...

C++`
`

```
// C++ code for the above approach:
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
// Class to represent huffman tree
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
    Node *left, *right;
```

```
    Node(int x) {
```

```
        data = x;
```

```
        left = nullptr;
```

```
        right = nullptr;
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
// Custom min heap for Node class.
```

```
class Compare {
```

```
public:
```

```
    bool operator() (Node* a, Node* b) {
```

```
        return a->data > b->data;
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
// Function to traverse tree in preorder
```

```
// manner and push the huffman representation
```

```
// of each character.
```

```
void preOrder(Node* root, vector<string> &ans, string curr) {
```

```
    if (root == nullptr) return;
```

```
​
```

```
    // Leaf node represents a character.
```

```
    if (root->left == nullptr && root->right==nullptr) {
```

```
        ans.push_back(curr);
```

```
        return;
```

```
    }
```

```
​
```

```
    preOrder(root->left, ans, curr + '0');
```

```
    preOrder(root->right, ans, curr + '1');
```

```
}
```

```
​
```

```
vector<string> huffmanCodes(string s,vector<int> freq) {
```

```

```

```
    int n = s.length();
```

```

```

```
    // Min heap for node class.
```

```
    priority_queue<Node*, vector<Node*>, Compare> pq;
```

```
    for (int i=0; i<n; i++) {
```

```
        Node* tmp = new Node(freq[i]);
```

```
        pq.push(tmp);
```

```
    }
```

```
​
```

```
    // Construct huffman tree.
```

```
    while (pq.size()>=2) {
```

```

```

```
        // Left node
```

```
        Node* l = pq.top();
```

```
        pq.pop();
```

```

```

```
        // Right node
```

```
        Node* r = pq.top();
```

```
        pq.pop();
```

```
​
```

```
        Node* newNode = new Node(l->data + r->data);
```

```
        newNode->left = l;
```

```
        newNode->right = r;
```

```
​
```

```
        pq.push(newNode);
```

```
    }
```

```
​
```

```
    Node* root = pq.top();
```

```
    vector<string> ans;
```

```
    preOrder(root, ans, "");
```

```
    return ans;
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
    string s = "abcdef";
```

```
    vector<int> freq = {5, 9, 12, 13, 16, 45};
```

```
    vector<string> ans = huffmanCodes(s, freq);
```

```
    for (int i=0; i< ans.size(); i++) {
```

```
        cout << ans[i] << " ";
```

```
    }
```

```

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
0 100 101 1100 1101 111
```

**Time complexity:** O(nlogn) where n is the number of unique characters

**Space complexity :- O(n)**

#### Applications of Huffman Coding:

1. They are used for transmitting fax and text.
2. They are used by conventional compression formats like PKZIP, GZIP, etc.
3. Multimedia codecs like JPEG, PNG, and MP3 use Huffman encoding(to be more precise the prefix codes).

It is useful in cases where there is a series of frequently occurring characters.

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

HLS playlist request error at URL: https://videos.geeksforgeeks.org/cf9df2e9316ed746222a44a94d2992f4gfg-HuffmanCodingAlgorithm2024073115583920250110115923/video.m3u8.

Beginning of dialog window. Escape will cancel and close the window.

TextColorWhiteBlackRedGreenBlueYellowMagentaCyanTransparencyOpaqueSemi-TransparentBackgroundColorBlackWhiteRedGreenBlueYellowMagentaCyanTransparencyOpaqueSemi-TransparentTransparentWindowColorBlackWhiteRedGreenBlueYellowMagentaCyanTransparencyTransparentSemi-TransparentOpaque

Font Size50%75%100%125%150%175%200%300%400%Text Edge StyleNoneRaisedDepressedUniformDropshadowFont FamilyProportional Sans-SerifMonospace Sans-SerifProportional SerifMonospace SerifCasualScriptSmall Caps

Reset restore all settings to the default valuesDone

Close Modal Dialog

End of dialog window.

Huffman Coding

Comment


More info

[K](https://www.geeksforgeeks.org/user/kartik/)

[kartik](https://www.geeksforgeeks.org/user/kartik/)

Follow

347

Improve

Article Tags :

- [Greedy](https://www.geeksforgeeks.org/category/dsa/algorithm/greedy/)
- [Heap](https://www.geeksforgeeks.org/category/dsa/data-structures/heap/)
- [DSA](https://www.geeksforgeeks.org/category/dsa/)
- [Amazon](https://www.geeksforgeeks.org/tag/amazon/)
- [Huffman Coding](https://www.geeksforgeeks.org/tag/huffman-coding/)
- [Morgan Stanley](https://www.geeksforgeeks.org/tag/morgan-stanley/)
- [Samsung](https://www.geeksforgeeks.org/tag/samsung/)
- [United Health Group](https://www.geeksforgeeks.org/tag/united-health-group/)
- [encoding-decoding](https://www.geeksforgeeks.org/tag/encoding-decoding/)
- [priority-queue](https://www.geeksforgeeks.org/tag/priority-queue/)

+6 More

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

Like347

![Lightbox](https://www.geeksforgeeks.org/dsa/huffman-coding-greedy-algo-3/)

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