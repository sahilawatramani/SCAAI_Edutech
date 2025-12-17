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

[Open In App](https://geeksforgeeksapp.page.link/?link=https://www.geeksforgeeks.org/dijkstras-shortest-path-algorithm-greedy-algo-7/?type%3Darticle%26id%3D27697&apn=free.programming.programming&isi=1641848816&ibi=org.geeksforgeeks.GeeksforGeeksDev&efr=1)

# Dijkstra's Algorithm to find Shortest Paths from a Source to all

Last Updated : 23 Jul, 2025

Comments

Improve

Suggest changes

540 Likes

Like

Report

Given a weighted undirected graph represented as an **edge** list and a source vertex **`src`**, find the shortest path distances from the source vertex to all other vertices in the graph. The graph contains **`V`** vertices, numbered from `0` to `V - 1`.

**Note:** The given graph does not contain any negative edge.

**Examples:**

> **Input:** src = 0, V = 5, edges\[\]\[\] = \[\[0, 1, 4\], \[0, 2, 8\], \[1, 4, 6\], \[2, 3, 2\], \[3, 4, 10\]\]
>
> ![1](https://media.geeksforgeeks.org/wp-content/uploads/20250409165423707485/1.webp)Graph with 5 node
>
> **Output:** 0 4 8 10 10
>
> **Explanation:** Shortest Paths:
>
> 0 to 1 = 4. 0 **→** 1
>
> 0 to 2 = 8. 0 **→** 2
>
> 0 to 3 = 10. 0 **→** 2 **→** 3
>
> 0 to 4 = 10. 0 **→** 1 **→** 4

[Try it on GfG Practice \\
\\
![redirect icon](https://media.geeksforgeeks.org/auth-dashboard-uploads/Group-arrow.svg)](https://www.geeksforgeeks.org/problems/implementing-dijkstra-set-1-adjacency-matrix/1)

### Dijkstra’s Algorithm using Min Heap - O(E\*logV) Time and O(V) Space

> In Dijkstra's Algorithm, the goal is to find the shortest distance from a given source node to all other nodes in the graph. As the source node is the starting point, its distance is initialized to zero. From there, we iteratively pick the unprocessed node with the minimum distance from the source, this is where a min-heap (priority queue) or a set is typically used for efficiency. For each picked node u, we update the distance to its neighbors v using the formula: **dist\[v\] = dist\[u\] + weight\[u\]\[v\],** but only if this new path offers a shorter distance than the current known one. This process continues until all nodes have been processed.

**Step-by-Step Implementation**

1. Set `dist[source]=0` and all other distances as `infinity`.
2. Push the source node into the min heap as a pair `<distance, node>` → i.e., `<0, source>`.
3. Pop the top element (node with the smallest distance) from the min heap.
1. For each adjacent neighbor of the current node:
2. Calculate the distance using the formula: ` `

      `     `**`dist[v] = dist[u] + weight[u][v]`**

           If this new distance is shorter than the current `dist[v]`, update it.

           Push the updated pair `<dist[v], v>` into the min heap
4. **Repeat** step 3 until the min heap is empty.
5. Return the distance array, which holds the shortest distance from the source to all nodes.

**Illustration:**

![Dijkstra-Algorithm-1.webp](https://media.geeksforgeeks.org/wp-content/uploads/20250409174759516287/Dijkstra-Algorithm-1.webp)![Dijkstra-Algorithm-1.webp](https://media.geeksforgeeks.org/wp-content/uploads/20250409174759516287/Dijkstra-Algorithm-1.webp)

![Dijkstra-Algorithm-2.webp](https://media.geeksforgeeks.org/wp-content/uploads/20250409174759325809/Dijkstra-Algorithm-2.webp)![Dijkstra-Algorithm-2.webp](https://media.geeksforgeeks.org/wp-content/uploads/20250409174759325809/Dijkstra-Algorithm-2.webp)

![Dijkstra-Algorithm-3.webp](https://media.geeksforgeeks.org/wp-content/uploads/20250409174759074048/Dijkstra-Algorithm-3.webp)![Dijkstra-Algorithm-3.webp](https://media.geeksforgeeks.org/wp-content/uploads/20250409174759074048/Dijkstra-Algorithm-3.webp)

![Dijkstra-Algorithm-4.webp](https://media.geeksforgeeks.org/wp-content/uploads/20250409174758792191/Dijkstra-Algorithm-4.webp)![Dijkstra-Algorithm-4.webp](https://media.geeksforgeeks.org/wp-content/uploads/20250409174758792191/Dijkstra-Algorithm-4.webp)

![Dijkstra-Algorithm-5.webp](https://media.geeksforgeeks.org/wp-content/uploads/20250409174758590898/Dijkstra-Algorithm-5.webp)![Dijkstra-Algorithm-5.webp](https://media.geeksforgeeks.org/wp-content/uploads/20250409174758590898/Dijkstra-Algorithm-5.webp)

![Dijkstra-Algorithm-6.webp](https://media.geeksforgeeks.org/wp-content/uploads/20250409174758259045/Dijkstra-Algorithm-6.webp)![Dijkstra-Algorithm-6.webp](https://media.geeksforgeeks.org/wp-content/uploads/20250409174758259045/Dijkstra-Algorithm-6.webp)

![Dijkstra-Algorithm-7.webp](https://media.geeksforgeeks.org/wp-content/uploads/20250409174757553078/Dijkstra-Algorithm-7.webp)![Dijkstra-Algorithm-7.webp](https://media.geeksforgeeks.org/wp-content/uploads/20250409174757553078/Dijkstra-Algorithm-7.webp)

PreviousPauseNext1 / 7

Loading Playground...

C++`
`

```
↔​
```

```
// Returns shortest distances from src to all other vertices
```

```
vector<int> dijkstra(int V, vector<vector<int>> &edges, int src){
```

```

```

```
    // Create adjacency list
```

```
    vector<vector<vector<int>>> adj = constructAdj(edges, V);
```

```
​
```

```
    // Create a priority queue to store vertices that
```

```
    // are being preprocessed.
```

```
    priority_queue<vector<int>, vector<vector<int>>,
```

```
                   greater<vector<int>>> pq;
```

```
​
```

```
    // Create a vector for distances and initialize all
```

```
    // distances as infinite
```

```
    vector<int> dist(V, INT_MAX);
```

```
​
```

```
    // Insert source itself in priority queue and initialize
```

```
    // its distance as 0.
```

```
    pq.push({0, src});
```

```
    dist[src] = 0;
```

```
​
```

```
    // Looping till priority queue becomes empty (or all
```

```
    // distances are not finalized)
```

```
    while (!pq.empty()){
```

```

```

```
        // The first vertex in pair is the minimum distance
```

```
        // vertex, extract it from priority queue.
```

```
        int u = pq.top()[1];
```

```
        pq.pop();
```

```
​
```

```
        // Get all adjacent of u.
```

```
        for (auto x : adj[u]){
```

```

```

```
            // Get vertex label and weight of current
```

```
            // adjacent of u.
```

```
            int v = x[0];
```

```
            int weight = x[1];
```

```
​
```

```
            // If there is shorter path to v through u.
```

```
            if (dist[v] > dist[u] + weight)
```

```
            {
```

```
                // Updating distance of v
```

```
                dist[v] = dist[u] + weight;
```

```
                pq.push({dist[v], v});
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
    return dist;
```

```
}
```

```
↔​
```

JavaPythonC#JavaScript

**Output**

```
0 4 8 10 10
```

**Time Complexity:** O(E\*logV), Where E is the number of edges and V is the number of vertices.

**Auxiliary Space:** O(V), Where V is the number of vertices, We do not count the adjacency list in auxiliary space as it is necessary for representing the input graph.

### Problems based on Shortest Path

- [Shortest Path in Directed Acyclic Graph](https://www.geeksforgeeks.org/dsa/shortest-path-for-directed-acyclic-graphs/)
- [Shortest path with one curved edge in an undirected Graph](https://www.geeksforgeeks.org/dsa/shortest-path-with-one-curved-edge-in-an-undirected-graph/)
- [Minimum Cost Path](https://www.geeksforgeeks.org/dsa/minimum-cost-path-left-right-bottom-moves-allowed/)
- [Path with smallest difference between consecutive cells](https://www.geeksforgeeks.org/dsa/path-with-smallest-difference-between-consecutive-cells-path-with-minimum-effort/)
- [Print negative weight cycle in a Directed Graph](https://www.geeksforgeeks.org/dsa/print-negative-weight-cycle-in-a-directed-graph/)
- [1st to Kth shortest path lengths in given Graph](https://www.geeksforgeeks.org/dsa/1st-to-kth-shortest-path-lengths-from-node-1-to-n-in-given-graph/)
- [Shortest path in a Binary Maze](https://www.geeksforgeeks.org/dsa/shortest-path-in-a-binary-maze/)
- [Minimum steps to reach target by a Knight](https://www.geeksforgeeks.org/dsa/minimum-steps-reach-target-knight/)
- [Number of ways to reach at destination in shortest time](https://www.geeksforgeeks.org/dsa/number-of-ways-to-reach-at-destination-in-shortest-time/)
- [Snake and Ladder Problem](https://www.geeksforgeeks.org/dsa/snake-ladder-problem-2/)
- [Word Ladder](https://www.geeksforgeeks.org/dsa/word-ladder-length-of-shortest-chain-to-reach-a-target-word/)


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

HLS playlist request error at URL: https://cdnvideos.geeksforgeeks.org/hls/31104f963ab4b9c6b31912d53af34bdegfg--20210405--copy--31104f963ab4b9c6b31912d53af34bdegfg-DijkstraAlgorithm.m3u8.

Beginning of dialog window. Escape will cancel and close the window.

TextColorWhiteBlackRedGreenBlueYellowMagentaCyanTransparencyOpaqueSemi-TransparentBackgroundColorBlackWhiteRedGreenBlueYellowMagentaCyanTransparencyOpaqueSemi-TransparentTransparentWindowColorBlackWhiteRedGreenBlueYellowMagentaCyanTransparencyTransparentSemi-TransparentOpaque

Font Size50%75%100%125%150%175%200%300%400%Text Edge StyleNoneRaisedDepressedUniformDropshadowFont FamilyProportional Sans-SerifMonospace Sans-SerifProportional SerifMonospace SerifCasualScriptSmall Caps

Reset restore all settings to the default valuesDone

Close Modal Dialog

End of dialog window.

Dijkstra's Shortest Path Algorithm

[Visit Course![explore course icon](https://media.geeksforgeeks.org/auth-dashboard-uploads/Vector11.svg)](https://www.geeksforgeeks.org/courses/dsa-self-paced?utm_source=geeksforgeeks&utm_medium=article_tab_visit_course&utm_campaign=gfg_dsasp)

Comment


More info

[K](https://www.geeksforgeeks.org/user/kartik/)

[kartik](https://www.geeksforgeeks.org/user/kartik/)

Follow

540

Improve

Article Tags :

- [Graph](https://www.geeksforgeeks.org/category/dsa/data-structures/graph/)
- [Greedy](https://www.geeksforgeeks.org/category/dsa/algorithm/greedy/)
- [DSA](https://www.geeksforgeeks.org/category/dsa/)
- [Amazon](https://www.geeksforgeeks.org/tag/amazon/)
- [Adobe](https://www.geeksforgeeks.org/tag/adobe/)
- [Morgan Stanley](https://www.geeksforgeeks.org/tag/morgan-stanley/)
- [Dijkstra](https://www.geeksforgeeks.org/tag/dijkstra/)
- [Samsung](https://www.geeksforgeeks.org/tag/samsung/)
- [Cisco](https://www.geeksforgeeks.org/tag/cisco/)
- [Accolite](https://www.geeksforgeeks.org/tag/accolite/)
- [Vizury Interactive Solutions](https://www.geeksforgeeks.org/tag/vizury-interactive-solutions/)
- [Shortest Path](https://www.geeksforgeeks.org/tag/shortest-path/)

+8 More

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

Like540

![Lightbox](https://www.geeksforgeeks.org/dsa/dijkstras-shortest-path-algorithm-greedy-algo-7/)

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