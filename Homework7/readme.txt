CS526 Homework Assignment 7
Zikai Zhou

Run the commands from the Homework7 directory with Python 3. If your
Windows terminal starts Python 3 with "python", use "python" in place
of "python3". The four sorting programs share sort_io.py, which reads
one integer per line and prints the full list before and after sorting.

Problem 1 | Merge sort, quick sort and insertion sort (25 points)
================================================================

Solution

Merge sort. The first unused value in a sorted half is the smallest
value left in that half. That observation lets merge_sort.py merge two
halves by looking at just two values at a time. It splits the list until
each piece has at most one item, then merges the sorted pieces on the
way back up. For example, the first four values in small.txt are
[8, -3, 8, 0]. Their halves sort to [-3, 8] and [0, 8]. The merge
takes -3, then 0, then the left 8, and finally the remaining right 8.
Every choice puts the smallest remaining value next, and choosing the
left value on a tie preserves the order of equal items. There are
O(log n) levels with O(n) work per level, so the time is O(n log n)
and peak extra space is O(n). This is the divide-and-conquer pattern
from CS526 Lecture 6, Part 2, p. 6.

Quick sort. I use the last value of each range as the pivot. In
quick_sort.py, boundary is the next slot for a value at most as large
as the pivot. The scan moves each such value to boundary and advances
it. Every scanned value from boundary onward is greater than the pivot.
One final swap puts the pivot between the two groups. For [8, -3, 8, 0],
only -3 moves left during the scan. Swapping 0 into place gives
[-3, 0, 8, 8]. The pivot is now in its final position. Sorting the two
remaining ranges finishes the job. On average the time is O(n log n).
Already sorted input with this pivot can produce ranges of sizes n-1
and 0 at every step, taking O(n^2) time. The code recurses on the
shorter range and loops over the longer one, using O(log n) stack space.

Insertion sort. Before each pass, the values to the left of the new
value are already sorted. insertion_sort.py saves the new value, shifts
each larger neighbor one slot right, and writes the saved value into
the gap. In the example from CS526 Lecture 1, slide 20, inserting 3
into [1, 2, 5, 6, 7, 12] shifts 12, 7, 6 and 5. The gap is just after 2.
The prefix is now [1, 2, 3, 5, 6, 7, 12]. Each pass extends the sorted
prefix by one. Equal values stay in order because only larger values
move. A sorted list takes O(n) time. A reverse-sorted list can need
O(n^2) shifts. Extra space is O(1).

Runs (15, 50 and 500 integers per algorithm)

python3 merge_sort.py inputs/small.txt
python3 merge_sort.py inputs/medium.txt
python3 merge_sort.py inputs/large.txt > outputs/merge_500.txt

python3 quick_sort.py inputs/small.txt
python3 quick_sort.py inputs/medium.txt
python3 quick_sort.py inputs/large.txt > outputs/quick_500.txt

python3 insertion_sort.py inputs/small.txt
python3 insertion_sort.py inputs/medium.txt
python3 insertion_sort.py inputs/large.txt > outputs/insertion_500.txt

The large runs save both full 500-value lists. Their screenshots show
excerpts. The smaller runs print directly to the terminal.

Problem 2 | Least-significant-digit radix sort (25 points)
=========================================================

Solution

radix_sort.py uses base 10. It processes the ones digit, then the tens,
then the hundreds, continuing up to the highest place in the largest
value. The expression (value // place) % 10 also gives 0 for a missing
leading digit. The file radix_small.txt includes 0, repeated values
such as 72, and values ranging from a single digit to 1000.

Each pass uses a counting sort written in counting_pass. I count the
occurrences of the ten digits and take cumulative counts to locate the
end of each digit's section in the output. I read the input from right
to left. A value takes the last open spot in its section, leaving an
earlier spot for any equal digit that appeared earlier in the input.
The pass moves whole integers, so the other digits travel with them.

Stability is what makes the passes work together. Take [14, 5, 10].
The ones pass gives [10, 14, 5]. On the tens pass, 10 and 14 both have
digit 1. Their earlier order must survive, or 14 could end up before
10. The stable pass gives [5, 10, 14]. After each pass the numbers are
in order by all digits processed so far. Once the highest place has
been processed, that is the order of the full numbers. For d digit
places the time is O(n + d(n + 10)), including the initial scan for
the maximum. Extra space is O(n + 10).

Research reference for stable digit passes
MIT OpenCourseWare, 6.006 Introduction to Algorithms, Lecture 7,
"Counting Sort, Radix Sort, Lower Bounds for Sorting."
https://ocw.mit.edu/courses/6-006-introduction-to-algorithms-fall-2011/resources/lecture-7-counting-sort-radix-sort-lower-bounds-for-sorting/

Runs (15, 50 and 500 non-negative integers)

python3 radix_sort.py inputs/radix_small.txt
python3 radix_sort.py inputs/radix_medium.txt
python3 radix_sort.py inputs/radix_large.txt > outputs/radix_500.txt

Problem 3 | Stable matching with Gale-Shapley (50 points)
=======================================================

Solution

A match is tentative. Each free man tries his next choice, and each
woman keeps her favorite among the men who have proposed to her so far.

How the code represents the problem. stable_matching.py assigns people
integer IDs in input order. preferences[m] lists the women in the order
man m prefers. next_choice[m] points to his first untried woman.
rankings[w][m] gives the position of man m on woman w's list, with 0
meaning first choice. This table lets her compare two proposals in O(1) time.
partner[w] holds her current partner's ID or None. free_men is a stack
of unmatched men's IDs. The program prints the input, then walks the
women's IDs in order and prints each couple as <man> <woman>.

What happens on a proposal. Pop a free man, take the woman at his
next_choice position, and advance the position immediately. If she is
free, record the match. If she prefers him to her current partner,
replace the partner and put the displaced man back on the stack.
Otherwise, put the proposer back. In the assignment example, Beth
keeps Dave over Adam. Adam continues to Cara. Since Beth is listed
first, the output is Dave Beth followed by Adam Cara.

Why it finishes. Each proposal uses one previously untried pair, so
there are at most n^2 proposals. A woman who receives a proposal stays
matched thereafter. If a free man had tried all n women, all n women
would already have distinct partners, leaving no man free. Therefore
the stack empties with everyone paired.

Why it is stable. Suppose a man would prefer another woman to his
final partner. He must have proposed to her earlier. She rejected him
or later replaced him with someone she preferred. Her partner can only
improve from that point on, so she prefers her final partner to him.
Those two people cannot be a blocking pair.

Why proposing matters. Consider any stable matching S. Suppose a woman
rejects her partner from S, and take the first such rejection. She keeps
a man she prefers to her partner in S. That man already tried every
woman he likes better than her. None of those women can be his partner
in S, since that would require an earlier rejection by his partner in S.
He therefore prefers her to his partner in S, and she prefers him too.
This would block S. Thus a man can never be rejected by a woman he could
have in a stable matching. His final partner is his best stable choice.

Reading and validating all rankings takes O(n^2) time for n people on
each side (counting each name entry as one item). Each proposal uses a
constant number of lookups. Total time and space are O(n^2).

Input checks and the supplied files

By default the program requires a positive n, exactly 2n nonblank
person lines, distinct case-sensitive person names across both groups,
and each opposite-group name exactly once in every preference list.
It reports the first problem it finds and exits. In badInput.txt,
n is 10 but the file contains 23 person lines instead of 20.

Two supplied files conflict with the global name rule. Leslie occurs
once on each side in marriage_hundred.txt. In marraige_thousand.txt,
80 names occur on both sides, including Shelby. To run those two files
as supplied, add --allow-shared-names. This permits a name once per
group. The group and name together identify each person. The program still
checks every preference against the opposite roster. The original files are included
with their supplied names and contents.

Runs on the supplied files

python3 stable_matching.py inputs/marraige_ten.txt
python3 stable_matching.py inputs/marriage_hundred.txt --allow-shared-names > outputs/matches100.txt
python3 stable_matching.py inputs/marraige_thousand.txt --allow-shared-names > outputs/matches1000.txt
python3 stable_matching.py inputs/badInput.txt

The two larger outputs include the full input followed by every couple.
The screenshots also show the default checks on those same files.

python3 stable_matching.py inputs/marriage_hundred.txt
python3 stable_matching.py inputs/marraige_thousand.txt

Results

Checked all 10 couples against the ten.txt section of Marriage_answers.txt,
all 100 against hundred_ans.txt, and all 1000 against
marriage_thousand_ans.txt. Every couple matched the reference in the
specified order. The ten-person-per-side run starts with Robert Roberta
and ends with Travis Katie. The thousand-person-per-side run starts with
Marion Paulette and ends with Lucius Emily.
