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

[Open In App](https://geeksforgeeksapp.page.link/?link=https://www.geeksforgeeks.org/introduction-to-hashing-2/?type%3Darticle%26id%3D836992&apn=free.programming.programming&isi=1641848816&ibi=org.geeksforgeeks.GeeksforGeeksDev&efr=1)

# Introduction to Hashing

Last Updated : 23 Jul, 2025

Comments

Improve

Suggest changes

104 Likes

Like

Report

**Hashing** refers to the process of generating a small sized output (that can be used as index in a table) from an input of typically large and variable size. Hashing uses mathematical formulas known as hash functions to do the transformation. This technique determines an index or location for the storage of an item in a data structure called Hash Table.

![Introduction-to-Hashing](https://media.geeksforgeeks.org/wp-content/uploads/20240807120551/Introduction-to-Hashing.webp)Introduction to Hashing

## Hash Table Data Structure Overview

- It is one of the most widely used data structure after arrays.
- It mainly supports search, insert and delete in O(1) time on average which is more efficient than other popular data structures like arrays, Linked List and [Self Balancing BST](https://www.geeksforgeeks.org/dsa/self-balancing-binary-search-trees/).
- We use hashing for dictionaries, frequency counting, maintaining data for quick access by key, etc.
- Real World Applications include Database Indexing, Cryptography, Caches, Symbol Table and Dictionaries.
- There are mainly two forms of hash typically implemented in programming languages.

**Hash Set** : Collection of unique keys (Implemented as [Set in Python](https://www.geeksforgeeks.org/python/sets-in-python/), [Set in JavaScrtipt](https://www.geeksforgeeks.org/javascript/sets-in-javascript/), [unordered\_set in C++](https://www.geeksforgeeks.org/cpp/unordered_set-in-cpp-stl/) and [HashSet in Java](https://www.geeksforgeeks.org/java/hashset-in-java/).

**Hash Map**: Collection of key value pairs with keys being unique (Implemented as [dictionary in Python,](https://www.geeksforgeeks.org/python/python-dictionary/) [Map in JavaScript](https://www.geeksforgeeks.org/javascript/javascript-map/), [unordered\_map in C++](https://www.geeksforgeeks.org/cpp/unordered_map-in-cpp-stl/) and [HashMap in Java](https://www.geeksforgeeks.org/java/java-util-hashmap-in-java-with-examples/))

### Situations Where Hash is not Used

- Need to maintain sorted data along with search, insert and delete. We use a self balancing BST in these cases.
- When Strings are keys and we need operations like prefix search along with search, insert and delete. We use Trie in these cases.
- When we need operations like floor and ceiling along with search, insert and/or delete. We use Self Balancing BST in these cases.

## Components of Hashing

There are majorly three components of hashing:

1. **Key:** A Keycan be anything string or integer which is fed as input in the hash function the technique that determines an index or location for storage of an item in a data structure.
2. **Hash Function:** Receives the input key and returns the index of an element in an array called a hash table. The index is known as the hash index .
3. **Hash Table:** Hash table is typically an array of lists. It stores values corresponding to the keys. Hash stores the data in an associative manner in an array where each data value has its own unique index.

![Components-of-Hashing](https://media.geeksforgeeks.org/wp-content/uploads/20240508162701/Components-of-Hashing.webp)

## How does Hashing work?

Suppose we have a set of strings {“ab”, “cd”, “efg”} and we would like to store it in a table.

- **Step 1:** We know that hash functions (which is some mathematical formula) are used to calculate the hash value which acts as the index of the data structure where the value will be stored.
- **Step 2:** So, let's assign
  - “a” = 1,
  - “b”=2, .. etc, to all alphabetical characters.
- **Step 3:** Therefore, the numerical value by summation of all characters of the string:

> - “ab” = 1 + 2 = 3,
> - “cd” = 3 + 4 = 7 ,
> - “efg” = 5 + 6 + 7 = 18

- **Step 4:** Now, assume that we have a table of size 7 to store these strings. The hash function that is used here is the sum of the characters in **key mod Table size** . We can compute the location of the string in the array by taking the **sum(string) mod 7** .
- **Step 5:** So we will then store
  - “ab” in 3 mod 7 = 3,
  - “cd” in 7 mod 7 = 0, and
  - “efg” in 18 mod 7 = 4.

![Mapping-Key-with-indices-of-Array](https://media.geeksforgeeks.org/wp-content/uploads/20240514124555/Mapping-Key-with-indices-of-Array.webp)

The above technique enables us to calculate the location of a given string by using a simple hash function and rapidly find the value that is stored in that location. Therefore the idea of hashing seems like a great way to store (key, value) pairs of the data in a table.

## What is a Hash function?

A [hash function](https://www.geeksforgeeks.org/dsa/hash-functions-and-list-types-of-hash-functions/) creates a mapping from an input key to an index in hash table, this is done through the use of mathematical formulas known as hash functions. For example: Consider phone numbers as keys and a hash table of size 100. A simple example hash function can be to consider the last two digits of phone numbers so that we have valid array indexes as output. A good hash function should have the following properties:

1. Efficient
2. Should uniformly distribute the keys to each index of hash table.
3. Should minimize collisions (This and the below are mainly derived from the above 2nd point)
4. Should have a low load factor (number of items in the table divided by the size of the table).

## What is Collision in Hashing?

When two or more keys have the same hash value, a **collision** happens. If we consider the above example, the hash function we used is the sum of the letters, but if we examined the hash function closely then the problem can be easily visualised that for different strings same hash value is being generated by the hash function.

For example: {“ab”, “ba”} both have the same hash value, and string {“cd”,”be”} also generate the same hash value, etc. This is known as **collision** and it creates problem in searching, insertion, deletion, and updating of value.

![collision-in-hashing](https://media.geeksforgeeks.org/wp-content/uploads/20241223161945846651/collision-in-hashing.webp)Collision in Hashing

The probability of a hash collision depends on the size of the algorithm, the distribution of hash values and the efficiency of Hash function. To handle this collision, we use [**Collision Resolution Techniques**](https://www.geeksforgeeks.org/dsa/collision-resolution-techniques/).

## What is meant by Load Factor in Hashing?

The [load factor](https://www.geeksforgeeks.org/dsa/load-factor-and-rehashing/) of the hash table can be defined as the number of items the hash table contains divided by the size of the hash table. Load factor is the decisive parameter that is used when we want to rehash the previous hash function or want to add more elements to the existing hash table.

It helps us in determining the efficiency of the hash function i.e. it tells whether the hash function which we are using is distributing the keys uniformly or not in the hash table.

> Load Factor = Total elements in hash table/ Size of hash table

## What is Rehashing?

As the name suggests, [rehashing](https://www.geeksforgeeks.org/dsa/load-factor-and-rehashing/#:~:text=Rehashing%3A,and%20low%20complexity.) means hashing again. Basically, when the load factor increases to more than its predefined value (the default value of the load factor is 0.75), the complexity increases. So to overcome this, the size of the array is increased (doubled) and all the values are hashed again and stored in the new double-sized array to maintain a low load factor and low complexity.

## How to Create Your Own Hash Table?

- [You Own Hash Table with Chaining](https://www.geeksforgeeks.org/dsa/c-program-hashing-chaining/)
- [Your Own Hash Table with Linear Probing in Open Addressing](https://www.geeksforgeeks.org/dsa/implementing-hash-table-open-addressing-linear-probing-cpp/)
- [Your Own Hash Table with Quadratic Probing in Open Addressing](https://www.geeksforgeeks.org/dsa/quadratic-probing-in-hashing/)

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

HLS playlist request error at URL: https://cdnvideos.geeksforgeeks.org/hls/8276da5a28310ef7e62282e26681bf4bgfg--20210406--copy--8276da5a28310ef7e62282e26681bf4bgfg-1HashingIntroduction.m3u8.

Beginning of dialog window. Escape will cancel and close the window.

TextColorWhiteBlackRedGreenBlueYellowMagentaCyanTransparencyOpaqueSemi-TransparentBackgroundColorBlackWhiteRedGreenBlueYellowMagentaCyanTransparencyOpaqueSemi-TransparentTransparentWindowColorBlackWhiteRedGreenBlueYellowMagentaCyanTransparencyTransparentSemi-TransparentOpaque

Font Size50%75%100%125%150%175%200%300%400%Text Edge StyleNoneRaisedDepressedUniformDropshadowFont FamilyProportional Sans-SerifMonospace Sans-SerifProportional SerifMonospace SerifCasualScriptSmall Caps

Reset restore all settings to the default valuesDone

Close Modal Dialog

End of dialog window.

Introduction to Hashing

[Visit Course![explore course icon](https://media.geeksforgeeks.org/auth-dashboard-uploads/Vector11.svg)](https://www.geeksforgeeks.org/courses/dsa-self-paced?utm_source=gfg-page&utm_medium=gfg-page&utm_campaign=data-structures-and-algorithms-self-paced)

Comment


More info

[K](https://www.geeksforgeeks.org/user/kartik/)

[kartik](https://www.geeksforgeeks.org/user/kartik/)

Follow

104

Improve

Article Tags :

- [DSA](https://www.geeksforgeeks.org/category/dsa/)
- [HashTable](https://www.geeksforgeeks.org/tag/hashtable/)
- [HashSet](https://www.geeksforgeeks.org/tag/hashset/)
- [Hash](https://www.geeksforgeeks.org/tag/hash/)
- [Tutorials](https://www.geeksforgeeks.org/tag/tutorials/)
- [DSA-Blogs](https://www.geeksforgeeks.org/tag/dsa-blogs/)
- [DSA Tutorials](https://www.geeksforgeeks.org/tag/dsa-tutorials/)

+3 More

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

Like104

![Lightbox](https://www.geeksforgeeks.org/dsa/introduction-to-hashing-2/)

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