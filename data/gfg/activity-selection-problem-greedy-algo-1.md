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

[Open In App](https://geeksforgeeksapp.page.link/?link=https://www.geeksforgeeks.org/activity-selection-problem-greedy-algo-1/?type%3Darticle%26id%3D18528&apn=free.programming.programming&isi=1641848816&ibi=org.geeksforgeeks.GeeksforGeeksDev&efr=1)

# Activity Selection

Last Updated : 08 Sep, 2025

Comments

Improve

Suggest changes

386 Likes

Like

Report

Given two arrays **start\[\]** and **finish\[\]**, representing the start and finish times of activities. A person can perform only one activity at a time, and an activity can be performed only if its start time is greater than the finish time of the last chosen activity.

Find the maximum number of activities that can be performed without overlapping.

**Examples:**

> **Input:** start\[\] = \[1, 3, 0, 5, 8, 5\], finish\[\] = \[2, 4, 6, 7, 9, 9\]
>
> **Output:** 4
>
> **Explanation:** A person can perform at most four activities. The maximum set of activities that can be performed is {0, 1, 3, 4} (these are the indexes in the start\[\] and finish\[\] arrays).
>
> **Input:** start\[\] = \[10, 12, 20\], finish\[\] = \[20, 25, 30\]
>
> **Output:** 1
>
> **Explanation:** A person can perform at most one activity.

[Try it on GfG Practice \\
\\
![redirect icon](https://media.geeksforgeeks.org/auth-dashboard-uploads/Group-arrow.svg)](https://www.geeksforgeeks.org/problems/activity-selection-1587115620/1)

Table of Content

- [\[Naive Approach\] Generate All Subsets - O(2^n) Time and O(n) Space](https://www.geeksforgeeks.org/dsa/activity-selection-problem-greedy-algo-1/#naive-approach-generate-all-subsets-on2-2n-time-and-on-space)
- [\[Expected Approach 1\] - Using Sorting - O(n \* log(n)) Time and O(n) Space](https://www.geeksforgeeks.org/dsa/activity-selection-problem-greedy-algo-1/#expected-approach-1-using-sorting-on-logn-time-and-on-space)
- [\[Expected Approach 2\] - Using Priority Queue - O(n \* log(n)) Time and O(n) Space](https://www.geeksforgeeks.org/dsa/activity-selection-problem-greedy-algo-1/#expected-approach-2-using-priority-queue-on-logn-time-and-on-space)

### \[Naive Approach\] Generate All Subsets - O(2n) Time and O(n) Space

> [Generates all possible subsets](https://www.geeksforgeeks.org/dsa/backtracking-to-find-all-subsets/) of activities, where each subset represents a potential selection. For each subset, we check if the activities are mutually non-overlapping by comparing their time intervals pairwise. If a subset is valid and contains more activities than our current maximum, we update the maximum count. In the end, we get the size of the largest valid subset.

**Note:** Generating all possible subsets and checks them one by one will lead to an exponential time complexity, which becomes impossible to compute for larger values of n. Hence, this approach is not practical.

### \[Expected Approach 1\] - Using Sorting - O(n \* log(n)) Time and O(n) Space

> The problem can be solved using a [greedy approach](https://www.geeksforgeeks.org/dsa/greedy-algorithms/). The idea is that whenever multiple activities overlap, we should pick the one that finishes earliest, because finishing sooner leaves the most room to schedule upcoming activities. This way, the schedule stays flexible, and more activities can fit without conflict.

To achieve this, we sort all activities by their finishing times. Then, starting with the first one, we repeatedly pick the next activity that both starts after the last selected activity ends and has the earliest finish time among the remaining ones.

![Activity-Selection-Problem-01.webp](https://media.geeksforgeeks.org/wp-content/uploads/20250908170957716879/Activity-Selection-Problem-01.webp)![Activity-Selection-Problem-01.webp](https://media.geeksforgeeks.org/wp-content/uploads/20250908170957716879/Activity-Selection-Problem-01.webp)

![activity_selection_problem_02.webp](https://media.geeksforgeeks.org/wp-content/uploads/20250908170957882227/activity_selection_problem_02.webp)![activity_selection_problem_02.webp](https://media.geeksforgeeks.org/wp-content/uploads/20250908170957882227/activity_selection_problem_02.webp)

![Activity-Selection-Problem-03.webp](https://media.geeksforgeeks.org/wp-content/uploads/20250908170957597817/Activity-Selection-Problem-03.webp)![Activity-Selection-Problem-03.webp](https://media.geeksforgeeks.org/wp-content/uploads/20250908170957597817/Activity-Selection-Problem-03.webp)

![Activity-Selection-Problem-04.webp](https://media.geeksforgeeks.org/wp-content/uploads/20250908170957428943/Activity-Selection-Problem-04.webp)![Activity-Selection-Problem-04.webp](https://media.geeksforgeeks.org/wp-content/uploads/20250908170957428943/Activity-Selection-Problem-04.webp)

![Activity-Selection-Problem-05.webp](https://media.geeksforgeeks.org/wp-content/uploads/20250908170957240443/Activity-Selection-Problem-05.webp)![Activity-Selection-Problem-05.webp](https://media.geeksforgeeks.org/wp-content/uploads/20250908170957240443/Activity-Selection-Problem-05.webp)

![Activity-Selection-Problem-06.webp](https://media.geeksforgeeks.org/wp-content/uploads/20250908170957095101/Activity-Selection-Problem-06.webp)![Activity-Selection-Problem-06.webp](https://media.geeksforgeeks.org/wp-content/uploads/20250908170957095101/Activity-Selection-Problem-06.webp)

![Activity-Selection-Problem-07.webp](https://media.geeksforgeeks.org/wp-content/uploads/20250908170956951381/Activity-Selection-Problem-07.webp)![Activity-Selection-Problem-07.webp](https://media.geeksforgeeks.org/wp-content/uploads/20250908170956951381/Activity-Selection-Problem-07.webp)

PreviousPauseNext1 / 7

Loading Playground...

C++`
`

```
#include <iostream>
```

```
#include<vector>
```

```
#include<algorithm>
```

```
using namespace std;
```

```
​
```

```
bool compare(const vector<int>& a, const vector<int>& b) {
```

```
    return a[1] < b[1];
```

```
}
```

```
​
```

```
int activitySelection(vector<int> &start, vector<int> &finish) {
```

```
    vector<vector<int>> arr;
```

```

```

```
    for (int i = 0; i < start.size(); i++) {
```

```
        arr.push_back({start[i], finish[i]});
```

```
    }
```

```
​
```

```
    // Sort activities by finish time
```

```
    sort(arr.begin(), arr.end(), compare);
```

```

```

```
    // At least one activity can be performed
```

```
    int count = 1;
```

```

```

```
    // Index of last selected activity
```

```
    int j = 0;
```

```
​
```

```
    for (int i = 1; i < arr.size(); i++) {
```

```

```

```
        // Check if current activity starts
```

```
        // after last selected activity finishes
```

```
        if (arr[i][0] > arr[j][1]) {
```

```
            count++;
```

```

```

```
            // Update last selected activity
```

```
            j = i;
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
    return count;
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
    vector<int> start = {1, 3, 0, 5, 8, 5};
```

```
    vector<int> finish = {2, 4, 6, 7, 9, 9};
```

```
    cout << activitySelection(start, finish);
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

### \[Expected Approach 2\] - Using Priority Queue - O(n \* log(n)) Time and O(n) Space

> Instead of sorting, we can also use a [min-heap](https://www.geeksforgeeks.org/dsa/introduction-to-min-heap-data-structure/)(priority queue) to directly process activities in order of their finishing time. By storing each activity as (finish, start) in the heap, the activity with the earliest finish time is always available at the top. We then apply the same greedy rule as above: pick it if its start time is after the last chosen activity’s finish, update the finish time, and continue.

Loading Playground...

C++`
`

```
#include <iostream>
```

```
#include <vector>
```

```
#include <queue>
```

```
using namespace std;
```

```
​
```

```
int activitySelection(vector<int> &start, vector<int> &finish) {
```

```

```

```
    int ans = 0;
```

```
​
```

```
    // Minimum Priority Queue to sort activities in
```

```
    // ascending order of finishing time (end[i]).
```

```
    priority_queue<pair<int, int>,
```

```
        vector<pair<int, int>>, greater<pair<int, int>>> p;
```

```
​
```

```
    for (int i = 0; i < start.size(); i++) {
```

```
        p.push(make_pair(finish[i], start[i]));
```

```
    }
```

```
​
```

```
    // to store the end time of last activity
```

```
    int finishtime = -1;
```

```
​
```

```
    while (!p.empty()) {
```

```

```

```
        pair<int, int> activity = p.top();
```

```
        p.pop();
```

```

```

```
        if (activity.second > finishtime)
```

```
        {
```

```
            finishtime = activity.first;
```

```
            ans++;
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

```

```
    vector<int> start = {1, 3, 0, 5, 8, 5};
```

```
    vector<int> finish = {2, 4, 6, 7, 9, 9};
```

```
    cout << activitySelection(start, finish);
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

HLS playlist request error at URL: https://cdnvideos.geeksforgeeks.org/hls/e0be7e282aadb05110f072939c4ce02egfg--20210405--copy--e0be7e282aadb05110f072939c4ce02egfg-Activity-Selection-Problem.m3u8.

Beginning of dialog window. Escape will cancel and close the window.

TextColorWhiteBlackRedGreenBlueYellowMagentaCyanTransparencyOpaqueSemi-TransparentBackgroundColorBlackWhiteRedGreenBlueYellowMagentaCyanTransparencyOpaqueSemi-TransparentTransparentWindowColorBlackWhiteRedGreenBlueYellowMagentaCyanTransparencyTransparentSemi-TransparentOpaque

Font Size50%75%100%125%150%175%200%300%400%Text Edge StyleNoneRaisedDepressedUniformDropshadowFont FamilyProportional Sans-SerifMonospace Sans-SerifProportional SerifMonospace SerifCasualScriptSmall Caps

Reset restore all settings to the default valuesDone

Close Modal Dialog

End of dialog window.

Activity Selection Problem

[Visit Course![explore course icon](https://media.geeksforgeeks.org/auth-dashboard-uploads/Vector11.svg)](https://www.geeksforgeeks.org/courses/dsa-self-paced?utm_source=geeksforgeeks&utm_medium=article_tab_visit_course&utm_campaign=gfg_dsasp)

Comment


More info

[K](https://www.geeksforgeeks.org/user/kartik/)

[kartik](https://www.geeksforgeeks.org/user/kartik/)

Follow

386

Improve

Article Tags :

- [Greedy](https://www.geeksforgeeks.org/category/dsa/algorithm/greedy/)
- [DSA](https://www.geeksforgeeks.org/category/dsa/)
- [Amazon](https://www.geeksforgeeks.org/tag/amazon/)
- [Activity Selection Problem](https://www.geeksforgeeks.org/tag/activity-selection-problem/)
- [Morgan Stanley](https://www.geeksforgeeks.org/tag/morgan-stanley/)
- [Flipkart](https://www.geeksforgeeks.org/tag/flipkart/)
- [Facebook](https://www.geeksforgeeks.org/tag/facebook/)
- [MakeMyTrip](https://www.geeksforgeeks.org/tag/makemytrip/)
- [Visa](https://www.geeksforgeeks.org/tag/visa/)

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

Like386

![Lightbox](https://www.geeksforgeeks.org/dsa/activity-selection-problem-greedy-algo-1/)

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