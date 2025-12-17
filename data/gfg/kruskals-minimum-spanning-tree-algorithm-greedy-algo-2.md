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

[Open In App](https://geeksforgeeksapp.page.link/?link=https://www.geeksforgeeks.org/kruskals-minimum-spanning-tree-algorithm-greedy-algo-2/?type%3Darticle%26id%3D26604&apn=free.programming.programming&isi=1641848816&ibi=org.geeksforgeeks.GeeksforGeeksDev&efr=1)

# Kruskal’s Minimum Spanning Tree (MST) Algorithm

Last Updated : 26 Aug, 2025

Comments

Improve

Suggest changes

496 Likes

Like

Report

A minimum spanning tree(MST) or minimum weight spanning tree for a weighted, connected, and undirected graph is a [spanning tree](https://www.geeksforgeeks.org/dsa/spanning-tree/) (no cycles and connects all vertices) that has minimum weight. The weight of a spanning tree is the sum of all edges in the tree.

In Kruskal's algorithm, we sort all edges of the given graph in increasing order. Then it keeps on adding new edges and nodes in the MST if the newly added edge does not form a cycle. It picks the minimum weighted edge at first and the maximum weighted edge at last. Thus we can say that it makes a locally optimal choice in each step in order to find the optimal solution. Hence this is a [Greedy Algorithm](https://www.geeksforgeeks.org/dsa/introduction-to-greedy-algorithm-data-structures-and-algorithm-tutorials/).

## How to find MST using Kruskal's algorithm?

Below are the steps for finding MST using Kruskal's algorithm:

- Sort all the edges in a non-decreasing order of their weight.
- Pick the smallest edge. Check if it forms a cycle with the spanning tree formed so far. If the cycle is not formed, include this edge. Else, discard it.
- Repeat step 2 until there are (V-1) edges in the spanning tree.

Kruskal's Algorithm uses the [Disjoint Set Data Structure](https://www.geeksforgeeks.org/dsa/introduction-to-disjoint-set-data-structure-or-union-find-algorithm/) to detect cycles.

### Illustration:

> The graph contains 9 vertices and 14 edges. So, the minimum spanning tree formed will be having (9 - 1) = 8 edges.
>
> ![Kruskals-Minimum-Spanning-Tree-MST-Algorithm-1.webp](https://media.geeksforgeeks.org/wp-content/uploads/20250304173248762475/Kruskals-Minimum-Spanning-Tree-MST-Algorithm-1.webp)![Kruskals-Minimum-Spanning-Tree-MST-Algorithm-1.webp](https://media.geeksforgeeks.org/wp-content/uploads/20250304173248762475/Kruskals-Minimum-Spanning-Tree-MST-Algorithm-1.webp)
>
> ![Kruskals-Minimum-Spanning-Tree-MST-Algorithm-2.webp](https://media.geeksforgeeks.org/wp-content/uploads/20250304173249216333/Kruskals-Minimum-Spanning-Tree-MST-Algorithm-2.webp)![Kruskals-Minimum-Spanning-Tree-MST-Algorithm-2.webp](https://media.geeksforgeeks.org/wp-content/uploads/20250304173249216333/Kruskals-Minimum-Spanning-Tree-MST-Algorithm-2.webp)
>
> ![Kruskals-Minimum-Spanning-Tree-MST-Algorithm-3.webp](https://media.geeksforgeeks.org/wp-content/uploads/20250304173249434384/Kruskals-Minimum-Spanning-Tree-MST-Algorithm-3.webp)![Kruskals-Minimum-Spanning-Tree-MST-Algorithm-3.webp](https://media.geeksforgeeks.org/wp-content/uploads/20250304173249434384/Kruskals-Minimum-Spanning-Tree-MST-Algorithm-3.webp)
>
> ![Kruskals-Minimum-Spanning-Tree-MST-Algorithm-4.webp](https://media.geeksforgeeks.org/wp-content/uploads/20250304173249714256/Kruskals-Minimum-Spanning-Tree-MST-Algorithm-4.webp)![Kruskals-Minimum-Spanning-Tree-MST-Algorithm-4.webp](https://media.geeksforgeeks.org/wp-content/uploads/20250304173249714256/Kruskals-Minimum-Spanning-Tree-MST-Algorithm-4.webp)
>
> ![Kruskals-Minimum-Spanning-Tree-MST-Algorithm-5.webp](https://media.geeksforgeeks.org/wp-content/uploads/20250304173250080839/Kruskals-Minimum-Spanning-Tree-MST-Algorithm-5.webp)![Kruskals-Minimum-Spanning-Tree-MST-Algorithm-5.webp](https://media.geeksforgeeks.org/wp-content/uploads/20250304173250080839/Kruskals-Minimum-Spanning-Tree-MST-Algorithm-5.webp)
>
> ![Kruskals-Minimum-Spanning-Tree-MST-Algorithm-6.webp](https://media.geeksforgeeks.org/wp-content/uploads/20250304173250286931/Kruskals-Minimum-Spanning-Tree-MST-Algorithm-6.webp)![Kruskals-Minimum-Spanning-Tree-MST-Algorithm-6.webp](https://media.geeksforgeeks.org/wp-content/uploads/20250304173250286931/Kruskals-Minimum-Spanning-Tree-MST-Algorithm-6.webp)
>
> ![Kruskals-Minimum-Spanning-Tree-MST-Algorithm-7.webp](https://media.geeksforgeeks.org/wp-content/uploads/20250304173250619443/Kruskals-Minimum-Spanning-Tree-MST-Algorithm-7.webp)![Kruskals-Minimum-Spanning-Tree-MST-Algorithm-7.webp](https://media.geeksforgeeks.org/wp-content/uploads/20250304173250619443/Kruskals-Minimum-Spanning-Tree-MST-Algorithm-7.webp)
>
> ![Kruskals-Minimum-Spanning-Tree-MST-Algorithm-8.webp](https://media.geeksforgeeks.org/wp-content/uploads/20250304173250866697/Kruskals-Minimum-Spanning-Tree-MST-Algorithm-8.webp)![Kruskals-Minimum-Spanning-Tree-MST-Algorithm-8.webp](https://media.geeksforgeeks.org/wp-content/uploads/20250304173250866697/Kruskals-Minimum-Spanning-Tree-MST-Algorithm-8.webp)
>
> ![Kruskals-Minimum-Spanning-Tree-MST-Algorithm-9.webp](https://media.geeksforgeeks.org/wp-content/uploads/20250304173251141680/Kruskals-Minimum-Spanning-Tree-MST-Algorithm-9.webp)![Kruskals-Minimum-Spanning-Tree-MST-Algorithm-9.webp](https://media.geeksforgeeks.org/wp-content/uploads/20250304173251141680/Kruskals-Minimum-Spanning-Tree-MST-Algorithm-9.webp)
>
> ![Kruskals-Minimum-Spanning-Tree-MST-Algorithm-10.webp](https://media.geeksforgeeks.org/wp-content/uploads/20250305124734038631/Kruskals-Minimum-Spanning-Tree-MST-Algorithm-10.webp)![Kruskals-Minimum-Spanning-Tree-MST-Algorithm-10.webp](https://media.geeksforgeeks.org/wp-content/uploads/20250305124734038631/Kruskals-Minimum-Spanning-Tree-MST-Algorithm-10.webp)
>
> PreviousPauseNext1 / 10

[Try it on GfG Practice \\
\\
![redirect icon](https://media.geeksforgeeks.org/auth-dashboard-uploads/Group-arrow.svg)](https://www.geeksforgeeks.org/problems/minimum-spanning-tree-kruskals-algorithm/1)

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
// Disjoint set data struture
```

```
class DSU {
```

```
    vector<int> parent, rank;
```

```
​
```

```
public:
```

```
    DSU(int n) {
```

```
        parent.resize(n);
```

```
        rank.resize(n);
```

```
        for (int i = 0; i < n; i++) {
```

```
            parent[i] = i;
```

```
            rank[i] = 1;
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
    int find(int i) {
```

```
        return (parent[i] == i) ? i : (parent[i] = find(parent[i]));
```

```
    }
```

```
​
```

```
    void unite(int x, int y) {
```

```
        int s1 = find(x), s2 = find(y);
```

```
        if (s1 != s2) {
```

```
            if (rank[s1] < rank[s2]) parent[s1] = s2;
```

```
            else if (rank[s1] > rank[s2]) parent[s2] = s1;
```

```
            else parent[s2] = s1, rank[s1]++;
```

```
        }
```

```
    }
```

```
};
```

```
bool comparator(vector<int> &a,vector<int> &b){
```

```
   return a[2] < b[2];
```

```
}
```

```
int kruskalsMST(int V, vector<vector<int>> &edges) {
```

```

```

```
    // Sort all edges
```

```
    sort(edges.begin(), edges.end(),comparator);
```

```

```

```
    // Traverse edges in sorted order
```

```
    DSU dsu(V);
```

```
    int cost = 0, count = 0;
```

```

```

```
    for (auto &e : edges) {
```

```
        int x = e[0], y = e[1], w = e[2];
```

```

```

```
        // Make sure that there is no cycle
```

```
        if (dsu.find(x) != dsu.find(y)) {
```

```
            dsu.unite(x, y);
```

```
            cost += w;
```

```
            if (++count == V - 1) break;
```

```
        }
```

```
    }
```

```
    return cost;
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

```

```
    // An edge contains source, destination and weight
```

```
    vector<vector<int>> edges = {
```

```
        {0, 1, 10}, {1, 3, 15}, {2, 3, 4}, {2, 0, 6}, {0, 3, 5}
```

```
    };
```

```

```

```
    cout<<kruskalsMST(4, edges);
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
Following are the edges in the constructed MST
2 -- 3 == 4
0 -- 3 == 5
0 -- 1 == 10
Minimum Cost Spanning Tree: 19

```

**Time Complexity:** O(E \* log E) or O(E \* log V)

- Sorting of edges takes O(E\*logE) time.
- After sorting, we iterate through all edges and apply the find-union algorithm. The find and union operations can take at most O(logV) time.
- So overall complexity is O(E\*logE + E\*logV) time.
- The value of E can be at most O(V2), so O(logV) and O(logE) are the same. Therefore, the overall time complexity is O(E \* logE) or O(E\*logV)

**Auxiliary Space:** O(E+V), where V is the number of vertices and E is the number of edges in the graph.

### Problems based on Minimum Spanning Tree

- [Prim’s Algorithm for MST](https://www.geeksforgeeks.org/dsa/prims-minimum-spanning-tree-mst-greedy-algo-5/)
- [Minimum cost to connect all cities](https://www.geeksforgeeks.org/dsa/minimum-cost-connect-cities/)
- [Minimum cost to provide water](https://www.geeksforgeeks.org/dsa/minimum-cost-to-provide-water/)
- [Second Best Minimum Spanning Tree](https://www.geeksforgeeks.org/dsa/second-best-minimum-spanning-tree/)
- [Check if an edge is a part of any MST](https://www.geeksforgeeks.org/dsa/check-if-an-edge-is-a-part-of-any-minimum-spanning-tree/)
- [Minimize count of connections](https://www.geeksforgeeks.org/dsa/minimize-count-of-connections-required-to-be-rearranged-to-make-all-the-computers-connected/)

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

HLS playlist request error at URL: https://videos.geeksforgeeks.org/7c2975155eeffdf7efada6b70cc9614egfg-KruskalsAlgorithm20240821115112/video.m3u8.

Beginning of dialog window. Escape will cancel and close the window.

TextColorWhiteBlackRedGreenBlueYellowMagentaCyanTransparencyOpaqueSemi-TransparentBackgroundColorBlackWhiteRedGreenBlueYellowMagentaCyanTransparencyOpaqueSemi-TransparentTransparentWindowColorBlackWhiteRedGreenBlueYellowMagentaCyanTransparencyTransparentSemi-TransparentOpaque

Font Size50%75%100%125%150%175%200%300%400%Text Edge StyleNoneRaisedDepressedUniformDropshadowFont FamilyProportional Sans-SerifMonospace Sans-SerifProportional SerifMonospace SerifCasualScriptSmall Caps

Reset restore all settings to the default valuesDone

Close Modal Dialog

End of dialog window.

Kruskal’s Algorithm for Minimum Spanning Tree

Comment


More info

[K](https://www.geeksforgeeks.org/user/kartik/)

[kartik](https://www.geeksforgeeks.org/user/kartik/)

Follow

496

Improve

Article Tags :

- [Graph](https://www.geeksforgeeks.org/category/dsa/data-structures/graph/)
- [Greedy](https://www.geeksforgeeks.org/category/dsa/algorithm/greedy/)
- [DSA](https://www.geeksforgeeks.org/category/dsa/)
- [Kruskal](https://www.geeksforgeeks.org/tag/kruskal/)
- [Kruskal'sAlgorithm](https://www.geeksforgeeks.org/tag/kruskalsalgorithm/)
- [MST](https://www.geeksforgeeks.org/tag/mst/)

+2 More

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

Like496

![Lightbox](https://www.geeksforgeeks.org/dsa/kruskals-minimum-spanning-tree-algorithm-greedy-algo-2/)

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