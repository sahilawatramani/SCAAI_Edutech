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

[Open In App](https://geeksforgeeksapp.page.link/?link=https://www.geeksforgeeks.org/breadth-first-search-or-bfs-for-a-graph/?type%3Darticle%26id%3D18382&apn=free.programming.programming&isi=1641848816&ibi=org.geeksforgeeks.GeeksforGeeksDev&efr=1)

# Breadth First Search or BFS for a Graph

Last Updated : 28 Aug, 2025

Comments

Improve

Suggest changes

745 Likes

Like

Report

Given a **undirected graph** represented by an adjacency list **`adj`**, where each `adj[i]` represents the list of vertices connected to vertex `i`. Perform a **Breadth First Search (BFS)** traversal starting from vertex `0`, visiting vertices from left to right according to the adjacency list, and return a list containing the BFS traversal of the graph.

**Examples:**

> **Input:** adj\[\]\[\] = \[\[1,2\], \[0,2,3\], \[0,1,4\], \[1,4\], \[2,3\]\]
>
> ![Breadth-First-Search-or-BFS-for-a-Graph](https://media.geeksforgeeks.org/wp-content/uploads/20250421170444573292/Breadth-First-Search-or-BFS-for-a-Graph.webp)
>
> **Output:** \[0, 1, 2, 3, 4\]
>
> **Explanation:** Starting from 0, the BFS traversal will follow these steps:
>
> Visit 0 → Output: \[0\]
>
> Visit 1 (first neighbor of 0) → Output: \[0, 1\]
>
> Visit 2 (next neighbor of 0) → Output: \[0, 1, 2\]
>
> Visit 3 (next neighbor of 1) → Output: \[0, 1, 2, 3\]
>
> Visit 4 (neighbor of 2) → Final Output: \[0, 1, 2, 3, 4\]
>
> **Input:** adj\[\]\[\] = \[\[1, 2\], \[0, 2\], \[0, 1, 3, 4\], \[2\], \[2\]\]
>
> ![](https://media.geeksforgeeks.org/img-practice/prod/addEditProblem/700217/Web/Other/blobid1_1728648604.jpg)**Output:** \[0, 1, 2, 3, 4\]
>
> **Explanation:** Starting from 0, the BFS traversal proceeds as follows:
>
> Visit 0 → Output: \[0\]
>
> Visit 1 (the first neighbor of 0) → Output: \[0, 1\]
>
> Visit 2 (the next neighbor of 0) → Output: \[0, 1, 2\]
>
> Visit 3 (the first neighbor of 2 that hasn't been visited yet) → Output: \[0, 1, 2, 3\]
>
> Visit 4 (the next neighbor of 2) → Final Output: \[0, 1, 2, 3, 4\]

[Try it on GfG Practice \\
\\
![redirect icon](https://media.geeksforgeeks.org/auth-dashboard-uploads/Group-arrow.svg)](https://www.geeksforgeeks.org/problems/bfs-traversal-of-graph/1)

Table of Content

- [What is Breadth First Search?](https://www.geeksforgeeks.org/dsa/breadth-first-search-or-bfs-for-a-graph/#what-is-breadth-first-search)
- [BFS from a Given Source](https://www.geeksforgeeks.org/dsa/breadth-first-search-or-bfs-for-a-graph/#bfs-from-a-given-source)
- [BFS of the Disconnected Graph](https://www.geeksforgeeks.org/dsa/breadth-first-search-or-bfs-for-a-graph/#bfs-of-the-disconnected-graph)
- [Complexity Analysis of Breadth-First Search (BFS) Algorithm](https://www.geeksforgeeks.org/dsa/breadth-first-search-or-bfs-for-a-graph/#complexity-analysis-of-breadthfirst-search-bfs-algorithm)
- [Applications of BFS in Graphs](https://www.geeksforgeeks.org/dsa/breadth-first-search-or-bfs-for-a-graph/#applications-of-bfs-in-graphs)

### What is Breadth First Search?

> **Breadth First Search (BFS)** is a fundamental **graph traversal algorithm.** It begins with a node, then first traverses all its adjacent nodes. Once all adjacent are visited, then their adjacent are traversed.
>
> - BFS is different from [DFS](https://www.geeksforgeeks.org/dsa/depth-first-search-or-dfs-for-a-graph/) in a way that closest vertices are visited before others. We mainly traverse vertices level by level.
> - Popular graph algorithms like [Dijkstra's shortest path](https://www.geeksforgeeks.org/dsa/dijkstras-shortest-path-algorithm-greedy-algo-7/), [Kahn's Algorithm](https://www.geeksforgeeks.org/dsa/topological-sorting-indegree-based-solution/), and [Prim's algorithm](https://www.geeksforgeeks.org/dsa/prims-minimum-spanning-tree-mst-greedy-algo-5/) are based on BFS.
> - BFS itself can be used to detect cycle in a directed and undirected graph, find shortest path in an unweighted graph and many more problems.

### **BFS from a Given Source**

> The algorithm starts from a given source and explores all reachable vertices from the given source. It is similar to the [Breadth-First Traversal of a tree](https://www.geeksforgeeks.org/dsa/level-order-tree-traversal/). Like tree, we begin with the given source (in tree, we begin with root) and traverse vertices level by level using a queue data structure. The only catch here is that, unlike trees, graphs may contain cycles, so we may come to the same node again. To avoid processing a node more than once, we use a **Boolean** **visited** array.

![BFS-on-graph-01.webp](https://media.geeksforgeeks.org/wp-content/uploads/20250329162133066981/BFS-on-graph-01.webp)![BFS-on-graph-01.webp](https://media.geeksforgeeks.org/wp-content/uploads/20250329162133066981/BFS-on-graph-01.webp)

![BFS-on-graph-2.webp](https://media.geeksforgeeks.org/wp-content/uploads/20250329162133066981/BFS-on-graph-01.webp)![BFS-on-graph-2.webp](https://media.geeksforgeeks.org/wp-content/uploads/20250329162133066981/BFS-on-graph-01.webp)

![BFS-on-graph-3.webp](https://media.geeksforgeeks.org/wp-content/uploads/20250329162133066981/BFS-on-graph-01.webp)![BFS-on-graph-3.webp](https://media.geeksforgeeks.org/wp-content/uploads/20250329162133066981/BFS-on-graph-01.webp)

![BFS-on-graph-4.webp](https://media.geeksforgeeks.org/wp-content/uploads/20250329162133066981/BFS-on-graph-01.webp)![BFS-on-graph-4.webp](https://media.geeksforgeeks.org/wp-content/uploads/20250329162133066981/BFS-on-graph-01.webp)

![BFS-on-graph-5.webp](https://media.geeksforgeeks.org/wp-content/uploads/20250329162133066981/BFS-on-graph-01.webp)![BFS-on-graph-5.webp](https://media.geeksforgeeks.org/wp-content/uploads/20250329162133066981/BFS-on-graph-01.webp)

![BFS-on-graph-6.webp](https://media.geeksforgeeks.org/wp-content/uploads/20250329162133066981/BFS-on-graph-01.webp)![BFS-on-graph-6.webp](https://media.geeksforgeeks.org/wp-content/uploads/20250329162133066981/BFS-on-graph-01.webp)

![BFS-on-graph-7.webp](https://media.geeksforgeeks.org/wp-content/uploads/20250329162133066981/BFS-on-graph-01.webp)![BFS-on-graph-7.webp](https://media.geeksforgeeks.org/wp-content/uploads/20250329162133066981/BFS-on-graph-01.webp)

![BFS-on-graph-8.webp](https://media.geeksforgeeks.org/wp-content/uploads/20250329162133066981/BFS-on-graph-01.webp)![BFS-on-graph-8.webp](https://media.geeksforgeeks.org/wp-content/uploads/20250329162133066981/BFS-on-graph-01.webp)

PreviousPlayNext1 / 8

Follow the below given approach:

- **Initialization:** Enqueue the given source vertex into a queue and mark it as visited.
- **Exploration:** While the queue is not empty:
  - Dequeue a node from the queue and visit it (e.g., print its value).
  - For each unvisited neighbor of the dequeued node:
  - Enqueue the neighbor into the queue.
  - Mark the neighbor as visited.
- **Termination:** Repeat step 2 until the queue is empty.

This algorithm ensures that all nodes in the graph are visited in a breadth-first manner, starting from the starting node.

Loading Playground...

C++`
`

```
#include<bits/stdc++.h>
```

```
using namespace std;
```

```
​
```

```
// BFS from given source s
```

```
vector<int> bfs(vector<vector<int>>& adj)  {
```

```
    int V = adj.size();
```

```

```

```
    int s = 0; // source node
```

```
    // create an array to store the traversal
```

```
    vector<int> res;
```

```
​
```

```
    // Create a queue for BFS
```

```
    queue<int> q;
```

```

```

```
    // Initially mark all the vertices as not visited
```

```
    vector<bool> visited(V, false);
```

```
​
```

```
    // Mark source node as visited and enqueue it
```

```
    visited[s] = true;
```

```
    q.push(s);
```

```
​
```

```
    // Iterate over the queue
```

```
    while (!q.empty()) {
```

```

```

```
        // Dequeue a vertex from queue and store it
```

```
        int curr = q.front();
```

```
        q.pop();
```

```
        res.push_back(curr);
```

```
​
```

```
        // Get all adjacent vertices of the dequeued
```

```
        // vertex curr If an adjacent has not been
```

```
        // visited, mark it visited and enqueue it
```

```
        for (int x : adj[curr]) {
```

```
            if (!visited[x]) {
```

```
                visited[x] = true;
```

```
                q.push(x);
```

```
            }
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
    return res;
```

```
}
```

```
​
```

```
int main()  {
```

```
​
```

```
    vector<vector<int>> adj = {{1,2}, {0,2,3}, {0,4}, {1,4}, {2,3}};
```

```
    vector<int> ans = bfs(adj);
```

```
    for(auto i:ans) {
```

```
        cout<<i<<" ";
```

```
    }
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
0 1 2 3 4
```

### **BFS of the Disconnected Graph**

> The above implementation takes a source as an input and prints only those vertices that are reachable from the source and would not print all vertices in case of disconnected graph. Let us see the algorithm that prints all vertices without any source and the graph maybe disconnected.
>
> The algorithm is simple, instead of calling BFS for a single vertex, we call the above implemented BFS for all not yet visited vertices one by one.

Loading Playground...

C++`
`

```
#include<bits/stdc++.h>
```

```
using namespace std;
```

```
​
```

```
// BFS from given source s
```

```
void bfs(vector<vector<int>>& adj, int s,
```

```
        vector<bool>& visited, vector<int> &res) {
```

```
​
```

```
    // Create a queue for BFS
```

```
    queue<int> q;
```

```
​
```

```
    // Mark source node as visited and enqueue it
```

```
    visited[s] = true;
```

```
    q.push(s);
```

```
​
```

```
    // Iterate over the queue
```

```
    while (!q.empty()) {
```

```
​
```

```
        // Dequeue a vertex and store it
```

```
        int curr = q.front();
```

```
        q.pop();
```

```
        res.push_back(curr);
```

```
​
```

```
        // Get all adjacent vertices of the dequeued
```

```
        // vertex curr If an adjacent has not been
```

```
        // visited, mark it visited and enqueue it
```

```
        for (int x : adj[curr]) {
```

```
            if (!visited[x]) {
```

```
                visited[x] = true;
```

```
                q.push(x);
```

```
            }
```

```
        }
```

```
    }
```

```
}
```

```

```

```
// Perform BFS for the entire graph which maybe
```

```
// disconnected
```

```
vector<int> bfsDisconnected(vector<vector<int>>& adj) {
```

```
    int V = adj.size();
```

```
​
```

```
    // create an array to store the traversal
```

```
    vector<int> res;
```

```
​
```

```
    // Initially mark all the vertices as not visited
```

```
    vector<bool> visited(V, false);
```

```
​
```

```
    // perform BFS for each node
```

```
    for (int i = 0; i < adj.size(); ++i) {
```

```
        if (!visited[i]) {
```

```
            bfs(adj, i, visited, res);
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
    return res;
```

```
}
```

```
​
```

```
int main()  {
```

```
​
```

```
    vector<vector<int>> adj = { {1, 2}, {0}, {0},
```

```
                                {4}, {3, 5}, {4}};
```

```
    vector<int> ans = bfsDisconnected(adj);
```

```
    for(auto i:ans) {
```

```
        cout<<i<<" ";
```

```
    }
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
0 1 2 3 4 5
```

### Complexity Analysis of Breadth-First Search (BFS) Algorithm

> **Time Complexity: O(V + E),** BFS explores all the vertices and edges in the graph. In the worst case, it visits every vertex and edge once. Therefore, the time complexity of BFS is O(V + E), where V and E are the number of vertices and edges in the given graph.
>
> **Auxiliary Space: O(V),** BFS uses a queue to keep track of the vertices that need to be visited. In the worst case, the queue can contain all the vertices in the graph. Therefore, the space complexity of BFS is O(V).

### Applications of BFS in Graphs

BFS has various applications in graph theory and computer science, including:

- **Shortest Path Finding:** BFS can be used to find the shortest path between two nodes in an unweighted graph. By keeping track of the parent of each node during the traversal, the shortest path can be reconstructed.
- **Cycle Detection:** BFS can be used to detect cycles in a graph. If a node is visited twice during the traversal, it indicates the presence of a cycle.
- **Connected Components:** BFS can be used to identify connected components in a graph. Each connected component is a set of nodes that can be reached from each other.
- **Topological Sorting:** BFS can be used to perform topological sorting on a directed acyclic graph (DAG). Topological sorting arranges the nodes in a linear order such that for any edge (u, v), u appears before v in the order.
- **Level Order Traversal of Binary Trees:** BFS can be used to perform a level order traversal of a binary tree. This traversal visits all nodes at the same level before moving to the next level.
- **Network Routing:** BFS can be used to find the shortest path between two nodes in a network, making it useful for routing data packets in network protocols.

### Also Check:

> **Problems on BFS for a Graph**
>
> - [Find the level of a given node in an Undirected Graph](https://www.geeksforgeeks.org/dsa/find-the-level-of-given-node-in-an-undirected-graph/)
> - [Minimize maximum adjacent difference in a path from top-left to bottom-right](https://www.geeksforgeeks.org/dsa/minimize-maximum-adjacent-difference-in-a-path-from-top-left-to-bottom-right/)
> - [Minimum jump to the same value or adjacent to reach the end of an Array](https://www.geeksforgeeks.org/dsa/minimum-jumps-to-same-value-or-adjacent-to-reach-end-of-array/)
> - [Maximum coin in minimum time by skipping K obstacles along the path in Matrix](https://www.geeksforgeeks.org/dsa/maximum-coin-in-minimum-time-by-skipping-k-obstacles-along-path-in-matrix/)
> - [Check if all nodes of the Undirected Graph can be visited from the given Node](https://www.geeksforgeeks.org/dsa/check-if-all-nodes-of-undirected-graph-can-be-visited-from-given-node/)
> - [Minimum time to visit all nodes of a given Graph at least once](https://www.geeksforgeeks.org/dsa/minimum-time-to-visit-all-nodes-of-given-graph-at-least-once/)
> - [Minimize moves to the next greater element to reach the end of the Array](https://www.geeksforgeeks.org/dsa/minimize-moves-to-next-greater-element-to-reach-end-of-array/)
> - [Shortest path by removing K walls](https://www.geeksforgeeks.org/dsa/shortest-path-by-removing-k-walls/)
> - [Minimum time required to infect all the nodes of the Binary tree](https://www.geeksforgeeks.org/dsa/minimum-time-required-to-infect-all-the-nodes-of-binary-tree/)
> - [Check if destination of given Matrix is reachable with required values of cells](https://www.geeksforgeeks.org/dsa/check-if-destination-of-given-matrix-is-reachable-with-required-values-of-cells/)

### **Related Articles:**

> - [Recent Articles on BFS](https://www.geeksforgeeks.org/tag/bfs/?ref=appendix)
> - [Depth First Traversal](https://www.geeksforgeeks.org/dsa/depth-first-search-or-dfs-for-a-graph/)
> - [Applications of Breadth First Traversal](https://www.geeksforgeeks.org/dsa/applications-of-breadth-first-traversal/)
> - [Applications of Depth First Search](https://www.geeksforgeeks.org/dsa/applications-of-depth-first-search/)
> - [Time and Space Complexity of Breadth First Search (BFS)](https://www.geeksforgeeks.org/dsa/time-and-space-complexity-of-breadth-first-search-bfs/)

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

HLS playlist request error at URL: https://cdnvideos.geeksforgeeks.org/hls/eae0b85ed28800c8a96300fb709799f5gfg--20210331--copy--eae0b85ed28800c8a96300fb709799f5gfg-BFS-X3.m3u8.

Beginning of dialog window. Escape will cancel and close the window.

TextColorWhiteBlackRedGreenBlueYellowMagentaCyanTransparencyOpaqueSemi-TransparentBackgroundColorBlackWhiteRedGreenBlueYellowMagentaCyanTransparencyOpaqueSemi-TransparentTransparentWindowColorBlackWhiteRedGreenBlueYellowMagentaCyanTransparencyTransparentSemi-TransparentOpaque

Font Size50%75%100%125%150%175%200%300%400%Text Edge StyleNoneRaisedDepressedUniformDropshadowFont FamilyProportional Sans-SerifMonospace Sans-SerifProportional SerifMonospace SerifCasualScriptSmall Caps

Reset restore all settings to the default valuesDone

Close Modal Dialog

End of dialog window.

Breadth First Search

[Visit Course![explore course icon](https://media.geeksforgeeks.org/auth-dashboard-uploads/Vector11.svg)](https://www.geeksforgeeks.org/courses/dsa-self-paced?utm_source=geeksforgeeks&utm_medium=article_tab_visit_course&utm_campaign=gfg_dsasp)

Comment


More info

[K](https://www.geeksforgeeks.org/user/kartik/)

[kartik](https://www.geeksforgeeks.org/user/kartik/)

Follow

745

Improve

Article Tags :

- [DSA](https://www.geeksforgeeks.org/category/dsa/)
- [BFS](https://www.geeksforgeeks.org/tag/bfs/)
- [graph-basics](https://www.geeksforgeeks.org/tag/graph-basics/)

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

Like745

![Lightbox](https://www.geeksforgeeks.org/dsa/breadth-first-search-or-bfs-for-a-graph/)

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