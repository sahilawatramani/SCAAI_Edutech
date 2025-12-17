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

[Open In App](https://geeksforgeeksapp.page.link/?link=https://www.geeksforgeeks.org/depth-first-search-or-dfs-for-a-graph/?type%3Darticle%26id%3D18212&apn=free.programming.programming&isi=1641848816&ibi=org.geeksforgeeks.GeeksforGeeksDev&efr=1)

# Depth First Search or DFS for a Graph

Last Updated : 02 Sep, 2025

Comments

Improve

Suggest changes

584 Likes

Like

Report

In Depth First Search (or DFS) for a graph, we traverse all adjacent vertices one by one. When we traverse an adjacent vertex, we completely finish the traversal of all vertices reachable through that adjacent vertex. This is similar to a [depth first tree traversal](https://www.geeksforgeeks.org/dsa/dfs-traversal-of-a-tree-using-recursion/), where we first completely traverse the left subtree and then move to the right subtree. The key difference is that, unlike trees, graphs may contain cycles (a node may be visited more than once). To avoid processing a node multiple times, we use a boolean visited array.

**Example:**

> **Note :** There can be multiple DFS traversals of a graph according to the order in which we pick adjacent vertices. Here we pick vertices as per the insertion order.
>
> **Input:** adj = \[\[1, 2\], \[0, 2\], \[0, 1, 3, 4\], \[2\], \[2\]\]
>
> ![Input_undirected_Graph](https://media.geeksforgeeks.org/wp-content/uploads/20240809162859/Input_undirected_Graph.webp)
>
> **Output: \[** 0 1 2 3 4\]
>
> **Explanation:** The source vertex s is 0. We visit it first, then we visit an adjacent.
>
> Start at 0: Mark as visited. Output: 0
>
> Move to 1: Mark as visited. Output: 1
>
> Move to 2: Mark as visited. Output: 2
>
> Move to 3: Mark as visited. Output: 3 (backtrack to 2)
>
> Move to 4: Mark as visited. Output: 4 (backtrack to 2, then backtrack to 1, then to 0)
>
> Not that there can be more than one DFS Traversals of a Graph. For example, after 1, we may pick adjacent 2 instead of 0 and get a different DFS. Here we pick in the insertion order.
>
> **Input:**\[\[2,3,1\], \[0\], \[0,4\], \[0\], \[2\]\]
>
> ![Input_undirected_Graph2](https://media.geeksforgeeks.org/wp-content/uploads/20240809162955/Input_undirected_Graph2.webp)
>
> **Output:**\[0 2 4 3 1\]
>
> **Explanation:** DFS Steps:
>
> Start at 0: Mark as visited. Output: 0
>
> Move to 2: Mark as visited. Output: 2
>
> Move to 4: Mark as visited. Output: 4 (backtrack to 2, then backtrack to 0)
>
> Move to 3: Mark as visited. Output: 3 (backtrack to 0)
>
> Move to 1: Mark as visited. Output: 1 (backtrack to 0)

[Try it on GfG Practice \\
\\
![redirect icon](https://media.geeksforgeeks.org/auth-dashboard-uploads/Group-arrow.svg)](https://www.geeksforgeeks.org/problems/depth-first-traversal-for-a-graph/1)

Table of Content

- [DFS from a Given Source of Undirected Graph:](https://www.geeksforgeeks.org/dsa/depth-first-search-or-dfs-for-a-graph/#dfs-from-a-given-source-of-undirected-graph)
- [DFS for Complete Traversal of Disconnected Undirected Graph](https://www.geeksforgeeks.org/dsa/depth-first-search-or-dfs-for-a-graph/#dfs-for-complete-traversal-of-disconnected-undirected-graph)

## DFS from a Given Source of Undirected Graph:

> The algorithm starts from a given source and explores all reachable vertices from the given source. It is similar to [Preorder Tree Traversal](https://www.geeksforgeeks.org/preorder-traversal-of-binary-tree/) where we visit the root, then recur for its children. In a graph, there might be loops. So we use an extra visited array to make sure that we do not process a vertex again.

Let us understand the working of **Depth First Search** with the help of the following **Illustration:** for the **source as 0**.

![DFS-for-a-Graph-1.webp](https://media.geeksforgeeks.org/wp-content/uploads/20250328131732463659/DFS-for-a-Graph-1.webp)![DFS-for-a-Graph-1.webp](https://media.geeksforgeeks.org/wp-content/uploads/20250328131732463659/DFS-for-a-Graph-1.webp)

![DFS-for-a-Graph-2.webp](https://media.geeksforgeeks.org/wp-content/uploads/20250328131732463659/DFS-for-a-Graph-1.webp)![DFS-for-a-Graph-2.webp](https://media.geeksforgeeks.org/wp-content/uploads/20250328131732463659/DFS-for-a-Graph-1.webp)

![DFS-for-a-Graph-3.webp](https://media.geeksforgeeks.org/wp-content/uploads/20250328131732463659/DFS-for-a-Graph-1.webp)![DFS-for-a-Graph-3.webp](https://media.geeksforgeeks.org/wp-content/uploads/20250328131732463659/DFS-for-a-Graph-1.webp)

![DFS-for-a-Graph-4.webp](https://media.geeksforgeeks.org/wp-content/uploads/20250328131732463659/DFS-for-a-Graph-1.webp)![DFS-for-a-Graph-4.webp](https://media.geeksforgeeks.org/wp-content/uploads/20250328131732463659/DFS-for-a-Graph-1.webp)

![DFS-for-a-Graph-5.webp](https://media.geeksforgeeks.org/wp-content/uploads/20250328131732463659/DFS-for-a-Graph-1.webp)![DFS-for-a-Graph-5.webp](https://media.geeksforgeeks.org/wp-content/uploads/20250328131732463659/DFS-for-a-Graph-1.webp)

![DFS-for-a-Graph-6.webp](https://media.geeksforgeeks.org/wp-content/uploads/20250328131732463659/DFS-for-a-Graph-1.webp)![DFS-for-a-Graph-6.webp](https://media.geeksforgeeks.org/wp-content/uploads/20250328131732463659/DFS-for-a-Graph-1.webp)

![DFS-for-a-Graph-7.webp](https://media.geeksforgeeks.org/wp-content/uploads/20250328131732463659/DFS-for-a-Graph-1.webp)![DFS-for-a-Graph-7.webp](https://media.geeksforgeeks.org/wp-content/uploads/20250328131732463659/DFS-for-a-Graph-1.webp)

![DFS-for-a-Graph-8.webp](https://media.geeksforgeeks.org/wp-content/uploads/20250328131732463659/DFS-for-a-Graph-1.webp)![DFS-for-a-Graph-8.webp](https://media.geeksforgeeks.org/wp-content/uploads/20250328131732463659/DFS-for-a-Graph-1.webp)

![DFS-for-a-Graph-9.webp](https://media.geeksforgeeks.org/wp-content/uploads/20250328131732463659/DFS-for-a-Graph-1.webp)![DFS-for-a-Graph-9.webp](https://media.geeksforgeeks.org/wp-content/uploads/20250328131732463659/DFS-for-a-Graph-1.webp)

![DFS-for-a-Graph-10.webp](https://media.geeksforgeeks.org/wp-content/uploads/20250328131732463659/DFS-for-a-Graph-1.webp)![DFS-for-a-Graph-10.webp](https://media.geeksforgeeks.org/wp-content/uploads/20250328131732463659/DFS-for-a-Graph-1.webp)

PreviousPlayNext1 / 10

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
// Recursive function for DFS traversal
```

```
void dfsRec(vector<vector<int>> &adj, vector<bool> &visited, int s, vector<int> &res)
```

```
{
```

```
​
```

```
    visited[s] = true;
```

```
​
```

```
    res.push_back(s);
```

```
​
```

```
    // Recursively visit all adjacent vertices
```

```
    // that are not visited yet
```

```
    for (int i : adj[s])
```

```
        if (visited[i] == false)
```

```
            dfsRec(adj, visited, i, res);
```

```
}
```

```
​
```

```
// Main DFS function that initializes the visited array
```

```
// and call DFSRec
```

```
vector<int> DFS(vector<vector<int>> &adj)
```

```
{
```

```
    vector<bool> visited(adj.size(), false);
```

```
    vector<int> res;
```

```
    dfsRec(adj, visited, 0, res);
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
// To add an edge in an undirected graph
```

```
void addEdge(vector<vector<int>> &adj, int s, int t)
```

```
{
```

```
    adj[s].push_back(t);
```

```
    adj[t].push_back(s);
```

```
}
```

```
​
```

```
int main()
```

```
{
```

```
    int V = 5;
```

```
    vector<vector<int>> adj(V);
```

```
​
```

```
    // Add edges
```

```
    vector<vector<int>> edges = {{1, 2}, {1, 0}, {2, 0}, {2, 3}, {2, 4}};
```

```
    for (auto &e : edges)
```

```
        addEdge(adj, e[0], e[1]);
```

```
​
```

```
    // Starting vertex for DFS
```

```
    vector<int> res = DFS(adj); // Perform DFS starting from the source verte 0;
```

```
​
```

```
    for (int i = 0; i < V; i++)
```

```
        cout << res[i] << " ";
```

```
}
```

JavaPythonC#JavaScript

**Output**

```
0 1 2 3 4
```

**Time complexity:** O(V + E), where V is the number of vertices and E is the number of edges in the graph.

**Auxiliary Space:** O(V + E), since an extra visited array of size V is required, And stack size for recursive calls to dfsRec function.

Please refer [Complexity Analysis of Depth First Search](https://www.geeksforgeeks.org/time-and-space-complexity-of-depth-first-search-dfs/) for details.

## **DFS for Complete Traversal of Disconnected Undirected Graph**

> The above implementation takes a source as an input and prints only those vertices that are reachable from the source and would not print all vertices in case of disconnected graph. Let us now talk about the algorithm that prints all vertices without any source and the graph maybe disconnected.

The idea is simple, instead of calling DFS for a single vertex, we call the above implemented DFS for all all non-visited vertices one by one.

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
void addEdge(vector<vector<int>> &adj, int s, int t)
```

```
{
```

```
    adj[s].push_back(t);
```

```
    adj[t].push_back(s);
```

```
}
```

```
​
```

```
// Recursive function for DFS traversal
```

```
void dfsRec(vector<vector<int>> &adj, vector<bool> &visited, int s, vector<int> &res)
```

```
{
```

```
    // Mark the current vertex as visited
```

```
    visited[s] = true;
```

```
​
```

```
    res.push_back(s);
```

```
​
```

```
    // Recursively visit all adjacent vertices that are not visited yet
```

```
    for (int i : adj[s])
```

```
        if (visited[i] == false)
```

```
            dfsRec(adj, visited, i, res);
```

```
}
```

```
​
```

```
// Main DFS function to perform DFS for the entire graph
```

```
vector<int> DFS(vector<vector<int>> &adj)
```

```
{
```

```
    vector<bool> visited(adj.size(), false);
```

```
    vector<int> res;
```

```
    // Loop through all vertices to handle disconnected graph
```

```
    for (int i = 0; i < adj.size(); i++)
```

```
    {
```

```
        if (visited[i] == false)
```

```
        {
```

```
            // If vertex i has not been visited,
```

```
            // perform DFS from it
```

```
            dfsRec(adj, visited, i, res);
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
int main()
```

```
{
```

```
    int V = 6;
```

```
    // Create an adjacency list for the graph
```

```
    vector<vector<int>> adj(V);
```

```
​
```

```
    // Define the edges of the graph
```

```
    vector<vector<int>> edges = {{1, 2}, {2, 0}, {0, 3}, {4, 5}};
```

```
​
```

```
    // Populate the adjacency list with edges
```

```
    for (auto &e : edges)
```

```
        addEdge(adj, e[0], e[1]);
```

```
    vector<int> res = DFS(adj);
```

```
​
```

```
    for (auto it : res)
```

```
        cout << it << " ";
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
0 2 1 3 4 5
```

**Time complexity:** O(V + E). Note that the time complexity is same here because we visit every vertex at most once and every edge is traversed at most once (in directed) and twice in undirected.

**Auxiliary Space:** O(V + E), since an extra visited array of size V is required, And stack size for recursive calls to dfsRec function.

### **Related Articles:**

- [Depth First Search or DFS on Directed Graph](https://www.geeksforgeeks.org/depth-first-search-or-dfs-on-directed-graph/)
- [Breadth First Search or BFS for a Graph](https://www.geeksforgeeks.org/breadth-first-search-or-bfs-for-a-graph/)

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

Depth First Search

[Visit Course![explore course icon](https://media.geeksforgeeks.org/auth-dashboard-uploads/Vector11.svg)](https://www.geeksforgeeks.org/courses/dsa-self-paced?utm_source=geeksforgeeks&utm_medium=article_tab_visit_course&utm_campaign=gfg_dsasp)

![Video Thumbnail](https://media.geeksforgeeks.org/auth-dashboard-uploads/video_02082021.png)

## Depth First Search

![Video Thumbnail](https://media.geeksforgeeks.org/courses/DepthFirstSearch/DepthFirstSearchforaGraph20241227101401-small.png)

## Depth First Search

Comment


More info

[K](https://www.geeksforgeeks.org/user/kartik/)

[kartik](https://www.geeksforgeeks.org/user/kartik/)

Follow

584

Improve

Article Tags :

- [Graph](https://www.geeksforgeeks.org/category/dsa/data-structures/graph/)
- [Algorithms](https://www.geeksforgeeks.org/category/dsa/algorithm/)
- [DSA](https://www.geeksforgeeks.org/category/dsa/)
- [DFS](https://www.geeksforgeeks.org/tag/dfs/)
- [graph-basics](https://www.geeksforgeeks.org/tag/graph-basics/)

+1 More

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

Like584

![Lightbox](https://www.geeksforgeeks.org/dsa/depth-first-search-or-dfs-for-a-graph/)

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