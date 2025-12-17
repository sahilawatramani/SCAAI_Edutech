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

[Open In App](https://geeksforgeeksapp.page.link/?link=https://www.geeksforgeeks.org/rat-in-a-maze/?type%3Darticle%26id%3D13376&apn=free.programming.programming&isi=1641848816&ibi=org.geeksforgeeks.GeeksforGeeksDev&efr=1)

# Rat in a Maze

Last Updated : 23 Apr, 2025

Comments

Improve

Suggest changes

254 Likes

Like

Report

Given an **n x n** binary matrix representing a maze, where `1` means open and `0` means blocked, a rat starts at **`(0, 0)`** and needs to reach **`(n - 1, n - 1)`**.

The rat can move **up (** **`U`** **)**, **down (** **`D`** **)**, **left (** **`L`** **)**, and **right (** **`R`** **)**, but:

- It **cannot visit the same cell more than once**.
- It can **only move through cells with value** **`1`**.

Return **all possible** paths from the source to the destination as strings. If no path exists, return **`-1`**.

**Example:**

> **Input:**
>
> ![](https://www.geeksforgeeks.org/wp-content/uploads/ratinmaze_filled11.png)
>
> **Output:** DRDDRR
>
> **Explanation:**
>
> ![](https://www.geeksforgeeks.org/wp-content/uploads/ratinmaze_filled_path1.png)

### \[Approach\] Using BackTracking

> The main idea uses **DFS (Depth First Search)** to explore all possible paths from the source to the destination in the maze. The algorithm recursively builds paths, stores them when the destination is reached, and backtracks to explore alternative routes. It ensures that no cell is visited more than once in a given path by marking cells as visited during exploration and unvisited during backtracking.

Loading Playground...

C++`
`

```
// C++ Program to find all paths for a rat in a maze
```

```
// from source (0,0) to destination (n-1, n-1)
```

```
​
```

```
#include <iostream>
```

```
#include <vector>
```

```
#include <string>
```

```
using namespace std;
```

```
​
```

```
// Directions: Down, Left, Right, Up
```

```
string dir = "DLRU";
```

```
int dr[4] = {1, 0, 0, -1};
```

```
int dc[4] = {0, -1, 1, 0};
```

```
​
```

```
// Check if a cell is valid (inside the maze and open)
```

```
bool isValid(int r, int c, int n, vector<vector<int>>& maze) {
```

```
    return r >= 0 && c >= 0 && r < n && c < n && maze[r][c];
```

```
}
```

```
​
```

```
// Function to find all valid paths
```

```
void findPath(int r, int c, vector<vector<int>>& maze, string& path,
```

```
                                vector<string>& res) {
```

```
    int n = maze.size();
```

```
​
```

```
    // If destination is reached, store the path
```

```
    if (r == n - 1 && c == n - 1) {
```

```
        res.push_back(path);
```

```
        return;
```

```
    }
```

```

```

```
    // Mark current cell as blocked
```

```
    maze[r][c] = 0;
```

```
​
```

```
    for (int i = 0; i < 4; i++) {
```

```
        int nr = r + dr[i], nc = c + dc[i];
```

```
        if (isValid(nr, nc, n, maze)) {
```

```
            path.push_back(dir[i]);
```

```

```

```
            // Recurse to next cell
```

```
            findPath(nr, nc, maze, path, res);
```

```

```

```
            // Backtrack
```

```
            path.pop_back();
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
    // Unmark current cell
```

```
    maze[r][c] = 1;
```

```
}
```

```
​
```

```
// Function to find all paths and return them
```

```
vector<string> ratInMaze(vector<vector<int>>& maze) {
```

```
    vector<string> result;
```

```
    int n = maze.size();
```

```
    string path = "";
```

```
​
```

```
    if (maze[0][0] != 0 && maze[n - 1][n - 1] != 0) {
```

```

```

```
        // Start DFS from (0,0)
```

```
        findPath(0, 0, maze, path, result);
```

```
    }
```

```
​
```

```
    return result;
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
    vector<vector<int>> maze = {
```

```
        {1, 0, 0, 0},
```

```
        {1, 1, 0, 1},
```

```
        {1, 1, 0, 0},
```

```
        {0, 1, 1, 1}
```

```
    };
```

```
​
```

```
    // Call ratInMaze and get the result
```

```
    vector<string> result = ratInMaze(maze);
```

```
​
```

```
    // Print result in the main function
```

```
    if (result.empty()) {
```

```
        cout << -1 << endl;
```

```
    } else {
```

```
        for (const auto& p : result) {
```

```
            cout << p << " ";
```

```
        }
```

```
        cout << endl;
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
DDRDRR DRDDRR

```

**Time Complexity:** O(4n\*n), because on every cell we have to try 4 different directions.

**Auxiliary Space:** O(n\*n), Maximum Depth of the recursion tree.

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

The media could not be loaded, either because the server or network failed or because the format is not supported.

Beginning of dialog window. Escape will cancel and close the window.

TextColorWhiteBlackRedGreenBlueYellowMagentaCyanTransparencyOpaqueSemi-TransparentBackgroundColorBlackWhiteRedGreenBlueYellowMagentaCyanTransparencyOpaqueSemi-TransparentTransparentWindowColorBlackWhiteRedGreenBlueYellowMagentaCyanTransparencyTransparentSemi-TransparentOpaque

Font Size50%75%100%125%150%175%200%300%400%Text Edge StyleNoneRaisedDepressedUniformDropshadowFont FamilyProportional Sans-SerifMonospace Sans-SerifProportional SerifMonospace SerifCasualScriptSmall Caps

Reset restore all settings to the default valuesDone

Close Modal Dialog

End of dialog window.

Rat In a Maze

[Visit Course![explore course icon](https://media.geeksforgeeks.org/auth-dashboard-uploads/Vector11.svg)](https://www.geeksforgeeks.org/courses/dsa-self-paced?utm_source=geeksforgeeks&utm_medium=article_tab_visit_course&utm_campaign=gfg_dsasp)

Comment


More info

[K](https://www.geeksforgeeks.org/user/kartik/)

[kartik](https://www.geeksforgeeks.org/user/kartik/)

Follow

254

Improve

Article Tags :

- [Backtracking](https://www.geeksforgeeks.org/category/dsa/algorithm/backtracking/)
- [Matrix](https://www.geeksforgeeks.org/category/dsa/data-structures/matrix/)
- [DSA](https://www.geeksforgeeks.org/category/dsa/)
- [Amazon](https://www.geeksforgeeks.org/tag/amazon/)
- [Flipkart](https://www.geeksforgeeks.org/tag/flipkart/)
- [Drishti-Soft](https://www.geeksforgeeks.org/tag/drishti-soft/)
- [Yatra.com](https://www.geeksforgeeks.org/tag/yatra-com/)
- [Expedia](https://www.geeksforgeeks.org/tag/expedia/)
- [Paytm](https://www.geeksforgeeks.org/tag/paytm/)
- [MakeMyTrip](https://www.geeksforgeeks.org/tag/makemytrip/)
- [Visa](https://www.geeksforgeeks.org/tag/visa/)
- [Grofers](https://www.geeksforgeeks.org/tag/grofers/)
- [Numerify](https://www.geeksforgeeks.org/tag/numerify/)
- [Zycus](https://www.geeksforgeeks.org/tag/zycus/)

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

Like254

![Lightbox](https://www.geeksforgeeks.org/dsa/rat-in-a-maze/)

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