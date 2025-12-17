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

[Open In App](https://geeksforgeeksapp.page.link/?link=https://www.geeksforgeeks.org/open-addressing-collision-handling-technique-in-hashing/?type%3Darticle%26id%3D142807&apn=free.programming.programming&isi=1641848816&ibi=org.geeksforgeeks.GeeksforGeeksDev&efr=1)

# Open Addressing Collision Handling technique in Hashing

Last Updated : 23 Jul, 2025

Comments

Improve

Suggest changes

297 Likes

Like

Report

**Open Addressing** is a method for handling collisions. In Open Addressing, all elements are stored in the **hash table** itself. So at any point, the size of the table must be greater than or equal to the total number of keys (Note that we can increase table size by copying old data if needed). This approach is also known as closed hashing. This entire procedure is based upon probing. We will understand the types of probing ahead:

> - **Insert(k):** Keep probing until an empty slot is found. Once an empty slot is found, insert k.
> - **Search(k):** Keep probing until the slot's key doesn't become equal to k or an empty slot is reached.
> - **Delete(k)**: _**Delete operation is interesting**_. If we simply delete a key, then the search may fail. So slots of deleted keys are marked specially as "deleted".
>
>   The insert can insert an item in a deleted slot, but the search doesn't stop at a deleted slot.

## Different ways of Open Addressing:

### **1.** [**Linear Probing:**](https://www.geeksforgeeks.org/dsa/implementing-hash-table-open-addressing-linear-probing-cpp/)

In linear probing, the hash table is searched sequentially that starts from the original location of the hash. If in case the location that we get is already occupied, then we check for the next location.

> The function used for rehashing is as follows: rehash(key) = (n+1)%table-size.

**For example,** The typical gap between two probes is 1 as seen in the example below:

> Let **hash(x)** be the slot index computed using a hash function and **S** be the table size
>
> If slot hash(x) % S is full, then we try (hash(x) + 1) % S
>
> If (hash(x) + 1) % S is also full, then we try (hash(x) + 2) % S
>
> If (hash(x) + 2) % S is also full, then we try (hash(x) + 3) % S

**Example:** Let us consider a simple hash function as “key mod 5” and a sequence of keys that are to be inserted are 50, 70, 76, 85, 93.

![Linear-Probing-1.webp](https://media.geeksforgeeks.org/wp-content/uploads/20240612150409/Linear-Probing-1.webp)![Linear-Probing-1.webp](https://media.geeksforgeeks.org/wp-content/uploads/20240612150409/Linear-Probing-1.webp)

![Linear-Probing-2.webp](https://media.geeksforgeeks.org/wp-content/uploads/20240612150410/Linear-Probing-2.webp)![Linear-Probing-2.webp](https://media.geeksforgeeks.org/wp-content/uploads/20240612150410/Linear-Probing-2.webp)

![Linear-Probing-3.webp](https://media.geeksforgeeks.org/wp-content/uploads/20240612150410/Linear-Probing-3.webp)![Linear-Probing-3.webp](https://media.geeksforgeeks.org/wp-content/uploads/20240612150410/Linear-Probing-3.webp)

![Linear-Probing-4.webp](https://media.geeksforgeeks.org/wp-content/uploads/20240612150411/Linear-Probing-4.webp)![Linear-Probing-4.webp](https://media.geeksforgeeks.org/wp-content/uploads/20240612150411/Linear-Probing-4.webp)

![Linear-Probing-5.webp](https://media.geeksforgeeks.org/wp-content/uploads/20240612150411/Linear-Probing-5.webp)![Linear-Probing-5.webp](https://media.geeksforgeeks.org/wp-content/uploads/20240612150411/Linear-Probing-5.webp)

![Linear-Probing-6.webp](https://media.geeksforgeeks.org/wp-content/uploads/20240612150412/Linear-Probing-6.webp)![Linear-Probing-6.webp](https://media.geeksforgeeks.org/wp-content/uploads/20240612150412/Linear-Probing-6.webp)

PreviousPauseNext1 / 6

**Implementation :** Please refer [Program to implement Hash Table using Open Addressing](https://www.geeksforgeeks.org/dsa/program-to-implement-hash-table-using-open-addressing/)

**2\.** [**Quadratic Probing**](https://www.geeksforgeeks.org/dsa/quadratic-probing-in-hashing/)

If you observe carefully, then you will understand that the interval between probes will increase proportionally to the hash value. Quadratic probing is a method with the help of which we can solve the problem of clustering that was discussed above.  This method is also known as the **mid-square** method. In this method, we look for the **i** ****2**** **'th** slot in the **i** ****th**** iteration. We always start from the original hash location. If only the location is occupied then we check the other slots.

> let hash(x) be the slot index computed using hash function.
>
> If slot hash(x) % S is full, then we try (hash(x) + 1\*1) % S
>
> If (hash(x) + 1\*1) % S is also full, then we try (hash(x) + 2\*2) % S
>
> If (hash(x) + 2\*2) % S is also full, then we try (hash(x) + 3\*3) % S

**Example:** Let us consider table Size = 7, hash function as Hash(x) = x % 7 and collision resolution strategy to be f(i) = i2 . Insert = 22, 30, and 50.

![Quadratic-Probing-1.webp](https://media.geeksforgeeks.org/wp-content/uploads/20240517112156/Quadratic-Probing-1.webp)![Quadratic-Probing-1.webp](https://media.geeksforgeeks.org/wp-content/uploads/20240517112156/Quadratic-Probing-1.webp)

![Quadratic-Probing-2.webp](https://media.geeksforgeeks.org/wp-content/uploads/20240517112157/Quadratic-Probing-2.webp)![Quadratic-Probing-2.webp](https://media.geeksforgeeks.org/wp-content/uploads/20240517112157/Quadratic-Probing-2.webp)

![Quadratic-Probing-3.webp](https://media.geeksforgeeks.org/wp-content/uploads/20240517112158/Quadratic-Probing-3.webp)![Quadratic-Probing-3.webp](https://media.geeksforgeeks.org/wp-content/uploads/20240517112158/Quadratic-Probing-3.webp)

![Quadratic-Probing-4.webp](https://media.geeksforgeeks.org/wp-content/uploads/20240517112158/Quadratic-Probing-4.webp)![Quadratic-Probing-4.webp](https://media.geeksforgeeks.org/wp-content/uploads/20240517112158/Quadratic-Probing-4.webp)

PreviousPauseNext1 / 4

**Implementation :** Please refer [Program for Quadratic Probing in Hashing](https://www.geeksforgeeks.org/dsa/quadratic-probing-in-hashing/)

### **3.** [**Double Hashing**](https://www.geeksforgeeks.org/dsa/double-hashing/)

The intervals that lie between probes are computed by another hash function. Double hashing is a technique that reduces clustering in an optimized way. In this technique, the increments for the probing sequence are computed by using another hash function. We use another hash function hash2(x) and look for the i\*hash2(x) slot in the **i** ****th**** rotation.

> let hash(x) be the slot index computed using hash function.
>
> If slot hash(x) % S is full, then we try (hash(x) + 1\*hash2(x)) % S
>
> If (hash(x) + 1\*hash2(x)) % S is also full, then we try (hash(x) + 2\*hash2(x)) % S
>
> If (hash(x) + 2\*hash2(x)) % S is also full, then we try (hash(x) + 3\*hash2(x)) % S

**Example:** Insert the keys 27, 43, 692, 72 into the Hash Table of size 7. where first hash-function is **h1​(k) = k mod 7** and second hash-function is **h2(k) = 1 + (k mod 5)**

![Double-Hashing-1.webp](https://media.geeksforgeeks.org/wp-content/uploads/20250512131043272488/Double-Hashing-1.webp)![Double-Hashing-1.webp](https://media.geeksforgeeks.org/wp-content/uploads/20250512131043272488/Double-Hashing-1.webp)

![Double-Hashing-2-1.webp](https://media.geeksforgeeks.org/wp-content/uploads/20250512131042398809/Double-Hashing-2-1.webp)![Double-Hashing-2-1.webp](https://media.geeksforgeeks.org/wp-content/uploads/20250512131042398809/Double-Hashing-2-1.webp)

![Double-Hashing-3.webp](https://media.geeksforgeeks.org/wp-content/uploads/20250512131043084603/Double-Hashing-3.webp)![Double-Hashing-3.webp](https://media.geeksforgeeks.org/wp-content/uploads/20250512131043084603/Double-Hashing-3.webp)

![Double-Hashing-4.webp](https://media.geeksforgeeks.org/wp-content/uploads/20250512131042836159/Double-Hashing-4.webp)![Double-Hashing-4.webp](https://media.geeksforgeeks.org/wp-content/uploads/20250512131042836159/Double-Hashing-4.webp)

![Double-Hashing-5.webp](https://media.geeksforgeeks.org/wp-content/uploads/20250512131042591264/Double-Hashing-5.webp)![Double-Hashing-5.webp](https://media.geeksforgeeks.org/wp-content/uploads/20250512131042591264/Double-Hashing-5.webp)

PreviousPauseNext1 / 5

## **Comparison of the above three:**

Open addressing is a collision handling technique used in hashing where, when a collision occurs (i.e., when two or more keys map to the same slot), the algorithm looks for another empty slot in the hash table to store the collided key.

- In **linear probing**, the algorithm simply looks for the next available slot in the hash table and places the collided key there. If that slot is also occupied, the algorithm continues searching for the next available slot until an empty slot is found. This process is repeated until all collided keys have been stored. Linear probing has the best cache performance but suffers from clustering. One more advantage of Linear probing is easy to compute.
- In **quadratic probing**, the algorithm searches for slots in a more spaced-out manner. When a collision occurs, the algorithm looks for the next slot using an equation that involves the original hash value and a quadratic function. If that slot is also occupied, the algorithm increments the value of the quadratic function and tries again. This process is repeated until an empty slot is found. Quadratic probing lies between the two in terms of cache performance and clustering.
- In **double hashing**, the algorithm uses a second hash function to determine the next slot to check when a collision occurs. The algorithm calculates a hash value using the original hash function, then uses the second hash function to calculate an offset. The algorithm then checks the slot that is the sum of the original hash value and the offset. If that slot is occupied, the algorithm increments the offset and tries again. This process is repeated until an empty slot is found.  Double hashing has poor cache performance but no clustering. Double hashing requires more computation time as two hash functions need to be computed.

The choice of collision handling technique can have a significant impact on the performance of a hash table. Linear probing is simple and fast, but it can lead to clustering (i.e., a situation where keys are stored in long contiguous runs) and can degrade performance. Quadratic probing is more spaced out, but it can also lead to clustering and can result in a situation where some slots are never checked. Double hashing is more complex, but it can lead to more even distribution of keys and can provide better performance in some cases.

| S.No. | **Separate Chaining** | **Open Addressing** |
| --- | --- | --- |
| 1. | Chaining is Simpler to implement. | Open Addressing requires more computation. |
| 2. | In chaining, Hash table never fills up, we can always add more elements to chain. | In open addressing, table may become full. |
| 3. | Chaining is Less sensitive to the hash function or load factors. | Open addressing requires extra care to avoid clustering and load factor. |
| 4. | Chaining is mostly used when it is unknown how many and how frequently keys may be inserted or deleted. | Open addressing is used when the frequency and number of keys is known. |
| 5. | Cache performance of chaining is not good as keys are stored using linked list. | Open addressing provides better cache performance as everything is stored in the same table. |
| 6. | Wastage of Space (Some Parts of hash table in chaining are never used). | In Open addressing, a slot can be used even if an input doesn't map to it. |
| 7. | Chaining uses extra space for links. | No links in Open addressing |

**Note:** Cache performance of chaining is not good because when we traverse a Linked List, we are basically jumping from one node to another, all across the computer's memory. For this reason, the CPU cannot cache the nodes which aren't visited yet, this doesn't help us. But with Open Addressing, data isn't spread, so if the CPU detects that a segment of memory is constantly being accessed, it gets cached for quick access.

## **Performance of Open Addressing:**

Like Chaining, the performance of hashing can be evaluated under the assumption that each key is equally likely to be hashed to any slot of the table (simple uniform hashing)

> m = Number of slots in the hash table
>
> n = Number of keys to be inserted in the hash table
>
> Load factor α = n/m  ( < 1 )
>
> Expected time to search/insert/delete < 1/(1 - α)
>
> So Search, Insert and Delete take (1/(1 - α)) time

**Related Articles:**

[Hashing \| Set 1 (Introduction)](https://www.geeksforgeeks.org/dsa/what-is-hashing/)

[Hashing \| Set 2 (Separate Chaining)](https://www.geeksforgeeks.org/dsa/separate-chaining-collision-handling-technique-in-hashing/)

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

HLS playlist request error at URL: https://videos.geeksforgeeks.org/3a57d7b4b0b3443a26819ca7c7c97b72gfg-OpenAddressing2024082311533320250104110547/video.m3u8.

Beginning of dialog window. Escape will cancel and close the window.

TextColorWhiteBlackRedGreenBlueYellowMagentaCyanTransparencyOpaqueSemi-TransparentBackgroundColorBlackWhiteRedGreenBlueYellowMagentaCyanTransparencyOpaqueSemi-TransparentTransparentWindowColorBlackWhiteRedGreenBlueYellowMagentaCyanTransparencyTransparentSemi-TransparentOpaque

Font Size50%75%100%125%150%175%200%300%400%Text Edge StyleNoneRaisedDepressedUniformDropshadowFont FamilyProportional Sans-SerifMonospace Sans-SerifProportional SerifMonospace SerifCasualScriptSmall Caps

Reset restore all settings to the default valuesDone

Close Modal Dialog

End of dialog window.

Hashing \| Set 3 (Open Addressing)

Comment


More info

[K](https://www.geeksforgeeks.org/user/kartik/)

[kartik](https://www.geeksforgeeks.org/user/kartik/)

Follow

297

Improve

Article Tags :

- [Hash](https://www.geeksforgeeks.org/category/dsa/data-structures/hash/)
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

Like297

![Lightbox](https://www.geeksforgeeks.org/dsa/open-addressing-collision-handling-technique-in-hashing/)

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