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

[Open In App](https://geeksforgeeksapp.page.link/?link=https://www.geeksforgeeks.org/implement-stack-using-queue/?type%3Darticle%26id%3D26413&apn=free.programming.programming&isi=1641848816&ibi=org.geeksforgeeks.GeeksforGeeksDev&efr=1)

# Implement Stack using Queues

Last Updated : 18 Sep, 2025

Comments

Improve

Suggest changes

191 Likes

Like

Report

Implement a stack using queues. We are allowed to use only queue data structure.

![Dequeue-Operation-in-Queue-2](https://media.geeksforgeeks.org/wp-content/uploads/20250829162608668808/Dequeue-Operation-in-Queue-2.webp)

The stack should support the following operations:

> - **push(x):** Insert element x onto the top of the stack.
> - **pop():** Remove the element from the top of the stack. If the stack is empty, do nothing.
> - **top():** Return the element at the top of the stack. If the stack is empty, return -1.
> - **size():** Return the number of elements in the stack.

[Try it on GfG Practice \\
\\
![redirect icon](https://media.geeksforgeeks.org/auth-dashboard-uploads/Group-arrow.svg)](https://www.geeksforgeeks.org/problems/stack-using-two-queues/1)

Table of Content

- [\[Approach 1\] Using Two Queue - Push in O(n) and Pop() in O(1)](https://www.geeksforgeeks.org/dsa/implement-stack-using-queue/#approach-implement-stack-using-queues-by-making-push-operation-costly)
- [\[Approach 2\] Using Two Queue - Push in O(1) and Pop() in O(n)](https://www.geeksforgeeks.org/dsa/implement-stack-using-queue/#approach-1-using-two-queue-push-in-on-and-pop-in-o1)
- [\[Approach 3\] Using Single Queue - Push in O(n) and Pop() in O(1)](https://www.geeksforgeeks.org/dsa/implement-stack-using-queue/#approach-1-using-two-queue-push-in-on-and-pop-in-o1-1)

### \[Approach 1\] Using Two Queue - Push in O(n) and Pop() in O(1)

We will be using **two** [queues](https://www.geeksforgeeks.org/dsa/queue-data-structure/) (q1 and q2) to implement the stack operations.

> The main idea is to always keep the newly inserted element at the front of q1, so that both pop() and top() can directly access it. Queue q2 acts as a helper to rearrange elements during push().

**push(x):**

- Enqueue the new element x into q2.
- Move all elements from q1 into q2, one by one.
- Swap the names of q1 and q2. After the swap, q1 contains the updated stack order with the newest element at the front.

**pop():**

- If q1 is empty, the stack is empty (underflow condition).
- Otherwise, dequeue from the front of q1, which represents the top of the stack.

**top():**

- If q1 is empty, return -1.
- Otherwise, return the front element of q1, since it represents the current top of the stack.

**size():**

- Simply return the number of elements in q1, which tracks the current stack size.

Loading Playground...

C++`
`

```
#include <iostream>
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
class myStack {
```

```

```

```
    queue<int> q1, q2;
```

```
​
```

```
public:
```

```
    void push(int x) {
```

```

```

```
        // Push x first in empty q2
```

```
        q2.push(x);
```

```
​
```

```
        // Push all the remaining
```

```
        // elements in q1 to q2.
```

```
        while (!q1.empty()) {
```

```
            q2.push(q1.front());
```

```
            q1.pop();
```

```
        }
```

```
​
```

```
        // swap the names of two queues
```

```
        swap(q1, q2);
```

```
    }
```

```
​
```

```
    void pop()
```

```
    {
```

```
        // if no elements are there in q1
```

```
        if (q1.empty())
```

```
            return;
```

```
        q1.pop();
```

```
    }
```

```
​
```

```
    int top()
```

```
    {
```

```
        if (q1.empty())
```

```
            return -1;
```

```
        return q1.front();
```

```
    }
```

```
​
```

```
    int size() { return q1.size(); }
```

```
};
```

```
​
```

```
// Driver code
```

```
int main() {
```

```
    myStack st;
```

```
    st.push(1);
```

```
    st.push(2);
```

```
    st.push(3);
```

```
​
```

```
    cout << st.top() << endl;
```

```
    st.pop();
```

```
    cout << st.top() << endl;
```

```
    st.pop();
```

```
    cout << st.top() << endl;
```

```
​
```

```
    cout << st.size() << endl;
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
3
2
1
1

```

**Time Complexity:**

- **push operation**: O(n), as every new element must be inserted first into q2, then all elements from q1 are moved to q2.
- **pop operation**: O(1), since the top element is always at the front of q1.
- **top operation**: O(1), because the top can be accessed directly from the front of q1.
- **size operation**: O(1), as size is tracked by the queue.

**Auxiliary Space**: O(n)

### \[Approach 2\] Using Two Queue - Push in O(1) and Pop() in O(n)

We are implementing a stackusing two queues (q1 and q2).

> The idea is to make the push(x) operation simple, and adjust the order during pop() and top() so that the stack behavior (Last-In-First-Out) is preserved.

**push(x):**

- The element x is simply enqueued into q1. This keeps push() efficient.

**pop():**

- If q1 is empty, the stack is empty (underflow condition).
- Otherwise, move elements from q1 to q2 until only one element is left in q1.
- Remove this last element from q1 (which represents the top of the stack).
- Swap the names of q1 and q2 so that q1 again holds the current stack elements.

**top():**

- If q1 is empty, return -1.
- Otherwise, move elements from q1 to q2 until only one element is left.
- Store this last element (the top of the stack), then move it to q2 instead of discarding it.
- Swap q1 and q2 to restore order.
- Return the stored element.

**size():**

- Return the number of elements currently in q1, which represents the size of the stack.

Loading Playground...

C++`
`

```
#include <iostream>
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
class myStack {
```

```
    queue<int> q1, q2;
```

```
​
```

```
public:
```

```
​
```

```
    // insert element
```

```
    void push(int x) {
```

```
        q1.push(x);
```

```
    }
```

```
​
```

```
    // remove top element
```

```
    void pop() {
```

```
        if (q1.empty())
```

```
            return;
```

```
​
```

```
        while (q1.size() != 1) {
```

```
            q2.push(q1.front());
```

```
            q1.pop();
```

```
        }
```

```
        q1.pop();
```

```
        swap(q1, q2);
```

```
    }
```

```
​
```

```
    // return top element
```

```
    int top() {
```

```
        if (q1.empty())
```

```
            return -1;
```

```
​
```

```
        while (q1.size() != 1) {
```

```
            q2.push(q1.front());
```

```
            q1.pop();
```

```
        }
```

```

```

```
        int temp = q1.front();
```

```
        q1.pop();
```

```
        q2.push(temp);
```

```
        swap(q1, q2);
```

```
        return temp;
```

```
    }
```

```
​
```

```
    // return current size
```

```
    int size() {
```

```
        return q1.size();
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
int main() {
```

```
    myStack st;
```

```
    st.push(1);
```

```
    st.push(2);
```

```
    st.push(3);
```

```
​
```

```
    cout << st.top() << endl;
```

```
    st.pop();
```

```
    cout << st.top() << endl;
```

```
    st.pop();
```

```
    cout << st.top() << endl;
```

```
    cout << st.size() << endl;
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
3
2
1
1

```

**Time Complexity:**

- **push operation**: O(1), as the element is directly added to q1.
- **pop operation**: O(n), since all elements except the last need to be moved to q2 before removal.
- **top operation**: O(n), as we need to move elements to access the last inserted one.
- **size operation**: O(1), because queue maintains its size.

**Auxiliary Space:** O(n)

### \[Approach 3\] Using Single Queue - Push in O(n) and Pop() in O(1)

In this approach, we implement a stack using only one queue.

> The main idea is to always keep the most recently pushed element at the front of the queue, so that top() and pop() work in O(1) time.

**push(x):**

- Insert the new element at the back of the queue.
- Rotate the queue by repeatedly removing the front element and pushing it back until the new element comes to the front.
- After rotation, the newest element will be at the front, acting as the stack top.

**size():**

- Return the size of the queue.

**top():**

- Return the element at the front of the queue, since it represents the top of the stack.

**pop():**

- Simply dequeue the front element of the queue.

Loading Playground...

C++`
`

```
#include <iostream>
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
class myStack {
```

```
    queue<int> q;
```

```
​
```

```
public:
```

```
​
```

```
    // push element on top
```

```
    void push(int x) {
```

```
        q.push(x);
```

```
​
```

```
        int sz = q.size();
```

```
        for (int i = 0; i < sz - 1; i++) {
```

```
            q.push(q.front());
```

```
            q.pop();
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
    // remove top element
```

```
    void pop() {
```

```
        if (!q.empty())
```

```
            q.pop();
```

```
    }
```

```
​
```

```
    // return top element
```

```
    int top() {
```

```
        if (q.empty())
```

```
            return -1;
```

```
        return q.front();
```

```
    }
```

```
​
```

```
    // return current size
```

```
    int size() {
```

```
        return q.size();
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
int main() {
```

```
    myStack st;
```

```
    st.push(1);
```

```
    st.push(2);
```

```
    st.push(3);
```

```
​
```

```
    cout << st.top() << endl;
```

```
    st.pop();
```

```
    cout << st.top() << endl;
```

```
    st.pop();
```

```
    cout << st.top() << endl;
```

```
    cout << st.size() << endl;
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
3
2
1
1

```

**Time Complexity**:

- **push operation**: O(n), since after inserting the element, all previous elements must be rotated behind it.
- **pop operation**: O(1), as the top element is always at the front of the queue.
- **top operation**: O(1), because the most recent element is always at the front.
- **size operation**: O(1), queue keeps track of size.

**Auxiliary Space:** O(n)

Instream Video Player

Hi everyone. My name is Anita bansal. And today we are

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

HLS playlist request error at URL: https://videos.geeksforgeeks.org/hls/102b95bb505bb5163152010788089801gfg-15820240501161840.m3u8.

Beginning of dialog window. Escape will cancel and close the window.

TextColorWhiteBlackRedGreenBlueYellowMagentaCyanTransparencyOpaqueSemi-TransparentBackgroundColorBlackWhiteRedGreenBlueYellowMagentaCyanTransparencyOpaqueSemi-TransparentTransparentWindowColorBlackWhiteRedGreenBlueYellowMagentaCyanTransparencyTransparentSemi-TransparentOpaque

Font Size50%75%100%125%150%175%200%300%400%Text Edge StyleNoneRaisedDepressedUniformDropshadowFont FamilyProportional Sans-SerifMonospace Sans-SerifProportional SerifMonospace SerifCasualScriptSmall Caps

Reset restore all settings to the default valuesDone

Close Modal Dialog

End of dialog window.

Stack using two queues \| DSA Problem

Comment


More info

[K](https://www.geeksforgeeks.org/user/kartik/)

[kartik](https://www.geeksforgeeks.org/user/kartik/)

Follow

191

Improve

Article Tags :

- [Stack](https://www.geeksforgeeks.org/category/dsa/data-structures/stack/)
- [Queue](https://www.geeksforgeeks.org/category/dsa/data-structures/queue/)
- [DSA](https://www.geeksforgeeks.org/category/dsa/)
- [Amazon](https://www.geeksforgeeks.org/tag/amazon/)
- [Adobe](https://www.geeksforgeeks.org/tag/adobe/)
- [Oracle](https://www.geeksforgeeks.org/tag/oracle/)
- [D-E-Shaw](https://www.geeksforgeeks.org/tag/d-e-shaw/)
- [Snapdeal](https://www.geeksforgeeks.org/tag/snapdeal/)
- [Accolite](https://www.geeksforgeeks.org/tag/accolite/)
- [CouponDunia](https://www.geeksforgeeks.org/tag/coupondunia/)
- [Kritikal Solutions](https://www.geeksforgeeks.org/tag/kritikal-solutions/)
- [Grofers](https://www.geeksforgeeks.org/tag/grofers/)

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

Like191

![Lightbox](https://www.geeksforgeeks.org/dsa/implement-stack-using-queue/)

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