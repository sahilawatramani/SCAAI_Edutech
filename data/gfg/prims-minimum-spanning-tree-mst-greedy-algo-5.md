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

[Open In App](https://geeksforgeeksapp.page.link/?link=https://www.geeksforgeeks.org/prims-minimum-spanning-tree-mst-greedy-algo-5/?type%3Darticle%26id%3D27455&apn=free.programming.programming&isi=1641848816&ibi=org.geeksforgeeks.GeeksforGeeksDev&efr=1)

# Prim’s Algorithm for Minimum Spanning Tree (MST)

Last Updated : 29 Aug, 2025

Comments

Improve

Suggest changes

411 Likes

Like

Report

Prim’s algorithm is a Greedy algorithm like [Kruskal's algorithm](https://www.geeksforgeeks.org/dsa/kruskals-minimum-spanning-tree-algorithm-greedy-algo-2/). This algorithm always starts with a single node and moves through several adjacent nodes, in order to explore all of the connected edges along the way.

- The algorithm starts with an empty spanning tree.
- The idea is to maintain two sets of vertices. The first set contains the vertices already included in the MST, and the other set contains the vertices not yet included.
- At every step, it considers all the edges that connect the two sets and picks the minimum weight edge from these edges. After picking the edge, it moves the other endpoint of the edge to the set containing MST.

A group of edges that connects two sets of vertices in a graph is called Articulation Points (or Cut Vertices) in graph theory. So, at every step of Prim’s algorithm, find a cut, pick the minimum weight edge from the cut, and include this vertex in MST Set (the set that contains already included vertices).

## Working of the Prim's Algorithm

**Step 1:** Determine an arbitrary vertex as the starting vertex of the MST. We pick 0 in the below diagram.

**Step 2:** Follow steps 3 to 5 till there are vertices that are not included in the MST (known as fringe vertex).

**Step 3:** Find edges connecting any tree vertex with the fringe vertices.

**Step 4:** Find the minimum among these edges.

**Step 5:** Add the chosen edge to the MST. Since we consider only the edges that connect fringe vertices with the rest, we never get a cycle.

**Step 6:** Return the MST and exit

![Prims-Algorithm-1.webp](https://media.geeksforgeeks.org/wp-content/uploads/20250225154939293361/Prims-Algorithm-1.webp)![Prims-Algorithm-1.webp](https://media.geeksforgeeks.org/wp-content/uploads/20250225154939293361/Prims-Algorithm-1.webp)

![Prims-Algorithm-2.webp](https://media.geeksforgeeks.org/wp-content/uploads/20250225154939055549/Prims-Algorithm-2.webp)![Prims-Algorithm-2.webp](https://media.geeksforgeeks.org/wp-content/uploads/20250225154939055549/Prims-Algorithm-2.webp)

![Prims-Algorithm-3.webp](https://media.geeksforgeeks.org/wp-content/uploads/20250225154939505588/Prims-Algorithm-3.webp)![Prims-Algorithm-3.webp](https://media.geeksforgeeks.org/wp-content/uploads/20250225154939505588/Prims-Algorithm-3.webp)

![Prims-Algorithm-4.webp](https://media.geeksforgeeks.org/wp-content/uploads/20250225154939778378/Prims-Algorithm-4.webp)![Prims-Algorithm-4.webp](https://media.geeksforgeeks.org/wp-content/uploads/20250225154939778378/Prims-Algorithm-4.webp)

![Prims-Algorithm-5.webp](https://media.geeksforgeeks.org/wp-content/uploads/20250225154939980152/Prims-Algorithm-5.webp)![Prims-Algorithm-5.webp](https://media.geeksforgeeks.org/wp-content/uploads/20250225154939980152/Prims-Algorithm-5.webp)

![Prim-Algorithm-6.webp](https://media.geeksforgeeks.org/wp-content/uploads/20250225154940174320/Prim-Algorithm-6.webp)![Prim-Algorithm-6.webp](https://media.geeksforgeeks.org/wp-content/uploads/20250225154940174320/Prim-Algorithm-6.webp)

![Prims-Algorithm-7.webp](https://media.geeksforgeeks.org/wp-content/uploads/20250225154940434658/Prims-Algorithm-7.webp)![Prims-Algorithm-7.webp](https://media.geeksforgeeks.org/wp-content/uploads/20250225154940434658/Prims-Algorithm-7.webp)

![Prims-Algorithm-8.webp](https://media.geeksforgeeks.org/wp-content/uploads/20250225154940696307/Prims-Algorithm-8.webp)![Prims-Algorithm-8.webp](https://media.geeksforgeeks.org/wp-content/uploads/20250225154940696307/Prims-Algorithm-8.webp)

![Prims-Algorithm-9.webp](https://media.geeksforgeeks.org/wp-content/uploads/20250225154941373563/Prims-Algorithm-9.webp)![Prims-Algorithm-9.webp](https://media.geeksforgeeks.org/wp-content/uploads/20250225154941373563/Prims-Algorithm-9.webp)

![Prims-Algorithm-10.webp](https://media.geeksforgeeks.org/wp-content/uploads/20250225154942491145/Prims-Algorithm-10.webp)![Prims-Algorithm-10.webp](https://media.geeksforgeeks.org/wp-content/uploads/20250225154942491145/Prims-Algorithm-10.webp)

![Prims-Algorithm-11.webp](https://media.geeksforgeeks.org/wp-content/uploads/20250225154943178040/Prims-Algorithm-11.webp)![Prims-Algorithm-11.webp](https://media.geeksforgeeks.org/wp-content/uploads/20250225154943178040/Prims-Algorithm-11.webp)

![Prims-Algorithm-12.webp](https://media.geeksforgeeks.org/wp-content/uploads/20250225154944161024/Prims-Algorithm-12.webp)![Prims-Algorithm-12.webp](https://media.geeksforgeeks.org/wp-content/uploads/20250225154944161024/Prims-Algorithm-12.webp)

PreviousPauseNext1 / 12

### How to implement Prim's Algorithm?

Follow the given steps to utilize the **Prim's Algorithm** mentioned above for finding MST of a graph:

- Create a set **mstSet** that keeps track of vertices already included in MST.
- Assign a key value to all vertices in the input graph. Initialize all key values as INFINITE. Assign the key value as 0 for the first vertex so that it is picked first.
- While **mstSet** doesn't include all vertices
  - Pick a vertex **u** that is not there in **mstSet** and has a minimum key value.
  - Include **u** in the **mstSet**.
  - Update the key value of all adjacent vertices of **u**. To update the key values, iterate through all adjacent vertices. For every adjacent vertex **v**, if the weight of edge **u-v** is less than the previous key value of **v**, update the key value as the weight of **u-v**.

The idea of using key values is to pick the minimum weight edge from the cut. The key values are used only for vertices that are not yet included in MST, the key value for these vertices indicates the minimum weight edges connecting them to the set of vertices included in MST.

Below is the implementation of the approach:

[Try it on GfG Practice \\
\\
![redirect icon](https://media.geeksforgeeks.org/auth-dashboard-uploads/Group-arrow.svg)](https://www.geeksforgeeks.org/problems/minimum-spanning-tree/1)

Loading Playground...

C++`
`

```
// A C++ program for Prim's Minimum
```

```
// Spanning Tree (MST) algorithm. The program is
```

```
// for adjacency matrix representation of the graph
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
// A utility function to find the vertex with
```

```
// minimum key value, from the set of vertices
```

```
// not yet included in MST
```

```
int minKey(vector<int> &key, vector<bool> &mstSet) {
```

```

```

```
    // Initialize min value
```

```
    int min = INT_MAX, min_index;
```

```
​
```

```
    for (int v = 0; v < mstSet.size(); v++)
```

```
        if (mstSet[v] == false && key[v] < min)
```

```
            min = key[v], min_index = v;
```

```
​
```

```
    return min_index;
```

```
}
```

```
​
```

```
// A utility function to print the
```

```
// constructed MST stored in parent[]
```

```
void printMST(vector<int> &parent, vector<vector<int>> &graph) {
```

```
    cout << "Edge \tWeight\n";
```

```
    for (int i = 1; i < graph.size(); i++)
```

```
        cout << parent[i] << " - " << i << " \t"
```

```
             << graph[parent[i]][i] << " \n";
```

```
}
```

```
​
```

```
// Function to construct and print MST for
```

```
// a graph represented using adjacency
```

```
// matrix representation
```

```
void primMST(vector<vector<int>> &graph) {
```

```

```

```
    int V = graph.size();
```

```

```

```
    // Array to store constructed MST
```

```
    vector<int> parent(V);
```

```
​
```

```
    // Key values used to pick minimum weight edge in cut
```

```
    vector<int> key(V);
```

```
​
```

```
    // To represent set of vertices included in MST
```

```
    vector<bool> mstSet(V);
```

```
​
```

```
    // Initialize all keys as INFINITE
```

```
    for (int i = 0; i < V; i++)
```

```
        key[i] = INT_MAX, mstSet[i] = false;
```

```
​
```

```
    // Always include first 1st vertex in MST.
```

```
    // Make key 0 so that this vertex is picked as first
```

```
    // vertex.
```

```
    key[0] = 0;
```

```

```

```
    // First node is always root of MST
```

```
    parent[0] = -1;
```

```
​
```

```
    // The MST will have V vertices
```

```
    for (int count = 0; count < V - 1; count++) {
```

```

```

```
        // Pick the minimum key vertex from the
```

```
        // set of vertices not yet included in MST
```

```
        int u = minKey(key, mstSet);
```

```
​
```

```
        // Add the picked vertex to the MST Set
```

```
        mstSet[u] = true;
```

```
​
```

```
        // Update key value and parent index of
```

```
        // the adjacent vertices of the picked vertex.
```

```
        // Consider only those vertices which are not
```

```
        // yet included in MST
```

```
        for (int v = 0; v < V; v++)
```

```
​
```

```
            // graph[u][v] is non zero only for adjacent
```

```
            // vertices of m mstSet[v] is false for vertices
```

```
            // not yet included in MST Update the key only
```

```
            // if graph[u][v] is smaller than key[v]
```

```
            if (graph[u][v] && mstSet[v] == false
```

```
                && graph[u][v] < key[v])
```

```
                parent[v] = u, key[v] = graph[u][v];
```

```
    }
```

```
​
```

```
    // Print the constructed MST
```

```
    printMST(parent, graph);
```

```
}
```

```
​
```

```
// Driver's code
```

```
int main() {
```

```
    vector<vector<int>> graph = { { 0, 2, 0, 6, 0 },
```

```
                                { 2, 0, 3, 8, 5 },
```

```
                                { 0, 3, 0, 0, 7 },
```

```
                                { 6, 8, 0, 0, 9 },
```

```
                                { 0, 5, 7, 9, 0 } };
```

```
​
```

```
    // Print the solution
```

```
    primMST(graph);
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
Edge 	Weight
0 - 1 	2
1 - 2 	3
0 - 3 	6
1 - 4 	5

```

**Time Complexity:** O(V2), As, we are using adjacency matrix, if the input graph is represented using an adjacency list, then the time complexity of Prim's algorithm can be reduced to O((E+V) \* logV) with the help of a binary heap.

**Auxiliary Space:** O(V)

### **Optimized Implementation using Adjacency List Representation (of Graph) and Priority Queue**

> 1. We transform the adjacency matrix into adjacency list using **ArrayList<ArrayList<Integer>>**. in Java, list of list in Python
>
>    and array of vectors in C++.
> 2. Then we create a Pair class to store the vertex and its weight .
> 3. We sort the list on the basis of lowest weight.
> 4. We create priority queue and push the first vertex and its weight in the queue
> 5. Then we just traverse through its edges and store the least weight in a variable called **ans.**
> 6. At last after all the vertex we return the ans.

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
// Function to find sum of weights of edges of the Minimum Spanning Tree.
```

```
int spanningTree(int V, int E, vector<vector<int>> &edges) {
```

```

```

```
    // Create an adjacency list representation of the graph
```

```
    vector<vector<int>> adj[V];
```

```

```

```
    // Fill the adjacency list with edges and their weights
```

```
    for (int i = 0; i < E; i++) {
```

```
        int u = edges[i][0];
```

```
        int v = edges[i][1];
```

```
        int wt = edges[i][2];
```

```
        adj[u].push_back({v, wt});
```

```
        adj[v].push_back({u, wt});
```

```
    }
```

```

```

```
    // Create a priority queue to store edges with their weights
```

```
    priority_queue<pair<int,int>, vector<pair<int,int>>, greater<pair<int,int>>> pq;
```

```

```

```
    // Create a visited array to keep track of visited vertices
```

```
    vector<bool> visited(V, false);
```

```

```

```
    // Variable to store the result (sum of edge weights)
```

```
    int res = 0;
```

```

```

```
    // Start with vertex 0
```

```
    pq.push({0, 0});
```

```

```

```
    // Perform Prim's algorithm to find the Minimum Spanning Tree
```

```
    while(!pq.empty()){
```

```
        auto p = pq.top();
```

```
        pq.pop();
```

```

```

```
        int wt = p.first;  // Weight of the edge
```

```
        int u = p.second;  // Vertex connected to the edge
```

```

```

```
        if(visited[u] == true){
```

```
            continue;  // Skip if the vertex is already visited
```

```
        }
```

```

```

```
        res += wt;  // Add the edge weight to the result
```

```
        visited[u] = true;  // Mark the vertex as visited
```

```

```

```
        // Explore the adjacent vertices
```

```
        for(auto v : adj[u]){
```

```
            // v[0] represents the vertex and v[1] represents the edge weight
```

```
            if(visited[v[0]] == false){
```

```
                pq.push({v[1], v[0]});  // Add the adjacent edge to the priority queue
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
    return res;  // Return the sum of edge weights of the Minimum Spanning Tree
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
    vector<vector<int>> graph = {{0, 1, 5},
```

```
                                {1, 2, 3},
```

```
                                {0, 2, 1}};
```

```
​
```

```
    cout << spanningTree(3, 3, graph) << endl;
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
4

```

**Time Complexity:** O((E+V)\*log(V)) where V is the number of vertex and E is the number of edges

**Auxiliary Space:** O(E+V) where V is the number of vertex and E is the number of edges

### Advantages and Disadvantages of Prim's algorithm

**Advantages:**

- Prim's algorithm is guaranteed to find the MST in a connected, weighted graph.
- It has a time complexity of O((E+V)\*log(V)) using a binary heap or Fibonacci heap, where E is the number of edges and V is the number of vertices.
- It is a relatively simple algorithm to understand and implement compared to some other MST algorithms.

**Disadvantages:**

- Like Kruskal's algorithm, Prim's algorithm can be slow on dense graphs with many edges, as it requires iterating over all edges at least once.
- Prim's algorithm relies on a priority queue, which can take up extra memory and slow down the algorithm on very large graphs.
- The choice of starting node can affect the MST output, which may not be desirable in some applications.

### Also Check:

> **Problems based on Minimum Spanning Tree**
>
> - [Kruskal's Algorithm for MST](https://www.geeksforgeeks.org/dsa/kruskals-minimum-spanning-tree-algorithm-greedy-algo-2/)
> - [Minimum cost to connect all cities](https://www.geeksforgeeks.org/dsa/minimum-cost-connect-cities/)
> - [Minimum cost to provide water](https://www.geeksforgeeks.org/dsa/minimum-cost-to-provide-water/)
> - [Second Best Minimum Spanning Tree](https://www.geeksforgeeks.org/dsa/second-best-minimum-spanning-tree/)
> - [Check if an edge is a part of any MST](https://www.geeksforgeeks.org/dsa/check-if-an-edge-is-a-part-of-any-minimum-spanning-tree/)
> - [Minimize count of connections](https://www.geeksforgeeks.org/dsa/minimize-count-of-connections-required-to-be-rearranged-to-make-all-the-computers-connected/)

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

The media could not be loaded, either because the server or network failed or because the format is not supported.

Beginning of dialog window. Escape will cancel and close the window.

TextColorWhiteBlackRedGreenBlueYellowMagentaCyanTransparencyOpaqueSemi-TransparentBackgroundColorBlackWhiteRedGreenBlueYellowMagentaCyanTransparencyOpaqueSemi-TransparentTransparentWindowColorBlackWhiteRedGreenBlueYellowMagentaCyanTransparencyTransparentSemi-TransparentOpaque

Font Size50%75%100%125%150%175%200%300%400%Text Edge StyleNoneRaisedDepressedUniformDropshadowFont FamilyProportional Sans-SerifMonospace Sans-SerifProportional SerifMonospace SerifCasualScriptSmall Caps

Reset restore all settings to the default valuesDone

Close Modal Dialog

End of dialog window.

Prim's Algorithm/Minimum Spanning Tree

[Visit Course![explore course icon](https://media.geeksforgeeks.org/auth-dashboard-uploads/Vector11.svg)](https://www.geeksforgeeks.org/courses/dsa-self-paced?utm_source=geeksforgeeks&utm_medium=article_tab_visit_course&utm_campaign=gfg_dsasp)

![Video Thumbnail](https://media.geeksforgeeks.org/courses/PrimsAlgorithmMinimumSpanningTree/Prim39sAlgorithmMinimumSpanningTree20241022172107-small.png)

## Prim's Algorithm/Minimum Spanning Tree

![Video Thumbnail](https://media.geeksforgeeks.org/geeksforgeeks/ImplementationofPrimsAlgorithm/ImplementationofPrimsAlgorithmusingPython20241022171801-small.png)

## Implementation of Prims Algorithm

Comment


More info

[K](https://www.geeksforgeeks.org/user/kartik/)

[kartik](https://www.geeksforgeeks.org/user/kartik/)

Follow

411

Improve

Article Tags :

- [Graph](https://www.geeksforgeeks.org/category/dsa/data-structures/graph/)
- [Greedy](https://www.geeksforgeeks.org/category/dsa/algorithm/greedy/)
- [DSA](https://www.geeksforgeeks.org/category/dsa/)
- [Amazon](https://www.geeksforgeeks.org/tag/amazon/)
- [Minimum Spanning Tree](https://www.geeksforgeeks.org/tag/minimum-spanning-tree/)
- [Samsung](https://www.geeksforgeeks.org/tag/samsung/)
- [Cisco](https://www.geeksforgeeks.org/tag/cisco/)
- [Prim's Algorithm.MST](https://www.geeksforgeeks.org/tag/prims-algorithm-mst/)

+4 More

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

Like411

![Lightbox](https://www.geeksforgeeks.org/dsa/prims-minimum-spanning-tree-mst-greedy-algo-5/)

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