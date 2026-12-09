CS526 Final Exam
Zikai Zhou

Run each command from the Final folder in PowerShell.

Problem 1 - The longest ski run

Solution

I treat each cell as a vertex, numbered row * columns + column. An edge
goes from a cell to any of its eight immediate neighbors that is strictly
lower. A downhill path can never return to a cell it visited, since its
altitude drops at every step.

Let steps[v] be the longest run starting at v, counted in moves. A cell
with no lower neighbor has 0 moves. Otherwise every run must first move
to some lower neighbor u. After that move, the best it can do is steps[u].
So steps[v] = 1 + max(steps[u]) over all lower neighbors. A neighbor with
the biggest drop need not have the longest run left, so I check them all.

I process cells from lowest altitude to highest. This is a reverse
topological order for the downhill graph. At each cell, I already know
the best run from every place I could move next. Equal heights can go
in any order because there is no edge between them. The helicopter can start
anywhere, so the answer is the largest entry in steps. For N cells,
ordering them takes O(N log N), checking their neighbors takes O(N),
and storage is O(N).

python ski.py ski-inputs/ski_input1.txt
python ski.py ski-inputs/ski_input2.txt
python ski.py ski-inputs/ski_input3.txt
python ski.py ski-inputs/ski_input4.txt
python ski.py ski-inputs/ski_input5.txt
python ski.py ski-inputs/ski_input6.txt
python ski.py ski-inputs/ski_input7.txt
python ski.py ski-inputs/ski_input8.txt

Problem 2 - Save the village from flooding

Solution

I fix the largest crack currently open, including any that just appeared.
Suppose a plan fixes a smaller crack B now and a larger crack A later.
Swap those two repairs. Until the second repair, the new plan leaves B
open where the old plan left A open. Both grow by one each turn, so B
stays smaller the whole time. After the second repair, the same cracks
are open in both plans. Draining and clamping the water at zero preserve
the ordering. Less incoming water cannot leave more water in the village.
This swap can be made at each turn, so fixing the largest crack gives
the lowest possible water level at every time. If this plan reaches the
evacuation threshold, every other plan has flooded by then as well.

A crack starting with size s at time a has size t + (s - a) at time t.
The t term is shared by every open crack. I use a min-heap with key a - s
to find the largest crack without updating old heap entries. I also keep
the sum of open sizes. After admitting arrivals and removing the largest,
the sum is exactly the water entering this turn. I update the water to
max(0, water + sum - drain) and check the threshold immediately. Equality
counts as FLOOD. For the next turn the sum grows by the number of cracks
left. With no cracks open, I jump to the next arrival and subtract the
drainage for the entire gap. Once all repairs are done, the water can
only fall, so the recorded peak is the SAFE result.

Each crack enters and leaves the heap at most once. With n arrivals
and at most k cracks open at once, time is O(n log(k+1)) for n > 0.
The sorted input is read one arrival ahead, so extra space is O(k+1).

python flood.py flood_inputs/flood_1.txt
python flood.py flood_inputs/flood_2.txt
python flood.py flood_inputs/flood_3.txt
python flood.py flood_inputs/flood_4.txt
python flood.py flood_inputs/flood_5.txt
python flood.py flood_inputs/flood_6.txt
python flood.py flood_inputs/flood_7.txt
python flood.py flood_inputs/flood_8.txt
python flood.py flood_inputs/flood_9.txt
python flood.py flood_inputs/flood_10.txt
python flood.py flood_inputs/flood_11.txt
python flood.py flood_inputs/flood_12.txt

Problem 3 - Paving the park trails

Solution

Kruskal considers trails from cheapest to most expensive, keeping input
order on a tie. I start with each site in its own group. Two sites have
the same union-find root exactly when paved trails already connect them.
Another trail between them would close a cycle. For different roots,
I pave the trail and join the smaller group under the larger root.
During a root search I shorten the parent links for later searches.
This also handles self-loops and repeated trails.

Why is it safe to take the cheapest trail joining two groups? Look at
one of those groups. Any spanning tree must cross from it to the rest
of the park. The chosen trail has minimum cost across that boundary.
A cheaper crossing would already have been accepted. Take a minimum
tree containing all earlier choices. If it omits this trail, adding it
creates a cycle. Another edge on that cycle crosses the same boundary, and it
costs at least as much. Replacing that edge keeps the tree connected
without raising its cost. Thus each choice still fits a minimum tree.

Each accepted trail joins two groups. After V - 1 acceptances only one
group remains, so I stop and print the selected trails in acceptance
order with their original endpoints. One site costs 0. If the trails
run out with groups still apart, the output is Cannot connect all sites.
For V sites and E trails, the time is O(V + E log(E+1)) and storage
is O(V + E).

python kruskal.py park_resources/park_input1.txt
python kruskal.py park_resources/park_input2.txt
python kruskal.py park_resources/park_input3.txt
python kruskal.py park_resources/park_input4.txt
python kruskal.py park_resources/park_input5.txt
python kruskal.py park_resources/park_input6.txt
python kruskal.py park_resources/park_input7.txt
python kruskal.py park_resources/park_input8.txt
