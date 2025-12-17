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

[Open In App](https://geeksforgeeksapp.page.link/?link=https://www.geeksforgeeks.org/searching-algorithms/?type%3Darticle%26id%3D1140032&apn=free.programming.programming&isi=1641848816&ibi=org.geeksforgeeks.GeeksforGeeksDev&efr=1)

# Searching Algorithms

Last Updated : 23 Jul, 2025

Comments

Improve

Suggest changes

26 Likes

Like

Report

**Searching algorithms** are essential tools in computer science used to locate specific items within a collection of data. In this tutorial, we are mainly going to focus upon searching in an array. When we search an item in an array, there are two most common algorithms used based on the type of input array.

- [**Linear Search**](https://www.geeksforgeeks.org/dsa/linear-search/): It is used for an unsorted array. It mainly does one by one comparison of the item to be search with array elements. It takes linear or O(n) Time.
- [**Binary Search**](https://www.geeksforgeeks.org/dsa/binary-search/) : It is used for a sorted array. It mainly compares the array's middle element first and if the middle element is same as input, then it returns. Otherwise it searches in either left half or right half based on comparison result (Whether the mid element is smaller or greater). This algorithm is faster than linear search and takes O(Log n) time.

One more common search technique is [Two Pointers Technique](https://www.geeksforgeeks.org/dsa/two-pointers-technique/) where we begin searching from both ends of the array.

## **Binary Search Implementations**

- [binary\_search, lower\_bound and upper\_bound in C++](https://www.geeksforgeeks.org/cpp/binary-search-functions-in-c-stl-binary_search-lower_bound-and-upper_bound/)
- [Arrays.binarySearch() in Java](https://www.geeksforgeeks.org/java/arrays-binarysearch-java-examples-set-1/)
- [Arrays.binarySearch() in Java for Search in subarray](https://www.geeksforgeeks.org/java/arrays-binarysearch-in-java-with-examples-set-2-search-in-subarray/)
- [Collections.binarySearch() in Java](https://www.geeksforgeeks.org/java/collections-binarysearch-java-examples/)
- [Bisect in Python](https://www.geeksforgeeks.org/python/bisect-algorithm-functions-in-python/)
- [List.BinarySearch in C#](https://www.geeksforgeeks.org/c-sharp/list-binarysearch-method-in-c-sharp/)

## **Easy Problems**

- [Largest in an Array](https://www.geeksforgeeks.org/dsa/program-to-find-largest-element-in-an-array/)
- [Second Largest in an array](https://www.geeksforgeeks.org/dsa/find-second-largest-element-array/)
- [Largest three in an array](https://www.geeksforgeeks.org/dsa/find-the-largest-three-elements-in-an-array/)
- [Missing Number](https://www.geeksforgeeks.org/dsa/find-the-missing-number/)
- [First Repeating](https://www.geeksforgeeks.org/dsa/find-first-repeating-element-array-integers/)
- [Missing and Repeating](https://www.geeksforgeeks.org/dsa/find-a-repeating-and-a-missing-number/)
- [Count 1’s in a sorted binary array](https://www.geeksforgeeks.org/dsa/count-1s-sorted-binary-array/)
- [k largest(or smallest) Elements](https://www.geeksforgeeks.org/dsa/k-largestor-smallest-elements-in-an-array/)
- [Kth smallest in row and column-wise sorted](https://www.geeksforgeeks.org/dsa/kth-smallest-element-in-a-row-wise-and-column-wise-sorted-2d-array/)
- [Common elements in 3 sorted](https://www.geeksforgeeks.org/dsa/find-common-elements-three-sorted-arrays/)
- [Ceiling](https://www.geeksforgeeks.org/dsa/ceiling-in-a-sorted-array/) & [Floor](https://www.geeksforgeeks.org/dsa/floor-in-a-sorted-array/) in a Sorted
- [Max in a Bitonic](https://www.geeksforgeeks.org/dsa/find-the-maximum-element-in-an-array-which-is-first-increasing-and-then-decreasing/)
- [More than n/k times Appearing](https://www.geeksforgeeks.org/dsa/given-an-array-of-of-size-n-finds-all-the-elements-that-appear-more-than-nk-times/)
- [Pair Sum Closest to Target](https://www.geeksforgeeks.org/dsa/2-sum-pair-sum-closest-to-target/)

## **Medium Problems**

- [Triplets with zero sum](https://www.geeksforgeeks.org/dsa/find-triplets-array-whose-sum-equal-zero/)
- [Partition Point](https://www.geeksforgeeks.org/dsa/find-the-element-before-which-all-the-elements-are-smaller-than-it-and-after-which-all-are-greater-than-it/)
- [Largest pair sum](https://www.geeksforgeeks.org/dsa/find-the-largest-pair-sum-in-an-unsorted-array/)
- [K’th Smallest in Unsorted Array](https://www.geeksforgeeks.org/dsa/kth-smallest-largest-element-in-unsorted-array/)
- [Search](https://www.geeksforgeeks.org/dsa/search-an-element-in-a-sorted-and-pivoted-array/), [Min](https://www.geeksforgeeks.org/dsa/find-minimum-element-in-a-sorted-and-rotated-array/) & [Max](https://www.geeksforgeeks.org/dsa/maximum-element-in-a-sorted-and-rotated-array/) in a Sorted & Rotated
- [Peak element](https://www.geeksforgeeks.org/dsa/find-a-peak-in-a-given-array/)
- [Fixed Point](https://www.geeksforgeeks.org/dsa/find-a-fixed-point-in-a-given-array/)
- [K Most Frequent Words](https://www.geeksforgeeks.org/dsa/find-the-k-most-frequent-words-from-a-file/)
- [K closest elements](https://www.geeksforgeeks.org/dsa/find-k-closest-elements-given-value/)
- [Closest Pair from two sorted](https://www.geeksforgeeks.org/dsa/given-two-sorted-arrays-number-x-find-pair-whose-sum-closest-x/)
- [Binary Search for Rationals](https://www.geeksforgeeks.org/dsa/binary-search-for-rational-numbers-without-using-floating-point-arithmetic/)
- [Missing Element in AP](https://www.geeksforgeeks.org/dsa/find-missing-number-arithmetic-progression/)

## **Hard Problems**

- [Median of two sorted](https://www.geeksforgeeks.org/dsa/median-of-two-sorted-arrays/)
- [Median of two sorted of different sizes](https://www.geeksforgeeks.org/dsa/median-of-two-sorted-arrays-of-different-sizes/)
- [Search in an almost sorted](https://www.geeksforgeeks.org/dsa/search-almost-sorted-array/)
- [Search in a sorted infinite](https://www.geeksforgeeks.org/dsa/find-position-element-sorted-array-infinite-numbers/)
- [Pair sum in a sorted and rotated](https://www.geeksforgeeks.org/dsa/given-a-sorted-and-rotated-array-find-if-there-is-a-pair-with-a-given-sum/)
- [K’th Smallest/Largest Element in Unsorted](https://www.geeksforgeeks.org/dsa/kth-smallest-largest-element-in-unsorted-array-worst-case-linear-time/)
- [K’th largest element in a stream](https://www.geeksforgeeks.org/dsa/kth-largest-element-in-a-stream/)

## More Searching Algorithms

- [Sentinel Linear Search](https://www.geeksforgeeks.org/dsa/sentinel-linear-search/)
- [Meta Binary Search \| One-Sided Binary Search](https://www.geeksforgeeks.org/dsa/meta-binary-search-one-sided-binary-search/)
- [Ternary Search](https://www.geeksforgeeks.org/dsa/ternary-search/)
- [Jump Search](https://www.geeksforgeeks.org/dsa/jump-search/)
- [Interpolation Search](https://www.geeksforgeeks.org/dsa/interpolation-search/)
- [Exponential Search](https://www.geeksforgeeks.org/dsa/exponential-search/)
- [Fibonacci Search](https://www.geeksforgeeks.org/dsa/fibonacci-search/)
- [Best First Search (Informed Search)](https://www.geeksforgeeks.org/dsa/best-first-search-informed-search/)

## **Comparisons**

- [Linear Search vs Binary Search](https://www.geeksforgeeks.org/dsa/linear-search-vs-binary-search/)
- [Interpolation search vs Binary search](https://www.geeksforgeeks.org/dsa/g-fact-84/)
- [Why is Binary Search preferred over Ternary Search?](https://www.geeksforgeeks.org/dsa/binary-search-preferred-ternary-search/)
- [Is Sentinel Linear Search better than normal Linear Search?](https://www.geeksforgeeks.org/dsa/is-sentinel-linear-search-better-than-normal-linear-search/)

**Quick Links:**

- [‘Practice Problems’ on Searching](https://www.geeksforgeeks.org/explore?page=1&category=Searching&sortBy=submissions)
- [Top Searching Interview Questions](https://www.geeksforgeeks.org/dsa/top-50-searching-coding-problems-for-interviews/)
- [‘Quizzes’ on Searching](https://www.geeksforgeeks.org/quizzes/top-mcqs-on-searching-algorithm-with-answers/)
- [Learn Data Structure and Algorithms \| DSA Tutorial](https://www.geeksforgeeks.org/dsa/dsa-tutorial-learn-data-structures-and-algorithms/)

Comment


More info

[H](https://www.geeksforgeeks.org/user/harendrakumar123/)

[harendrakumar123](https://www.geeksforgeeks.org/user/harendrakumar123/)

Follow

26

Improve

Article Tags :

- [Searching](https://www.geeksforgeeks.org/category/dsa/algorithm/searching/)
- [DSA](https://www.geeksforgeeks.org/category/dsa/)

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

Like26

![Lightbox](https://www.geeksforgeeks.org/dsa/searching-algorithms/)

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