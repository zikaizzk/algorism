zikai zhou
Problem 1
    Each cell is a vertex with edges to its lower neighbors, including
diagonals. I store the cells row by row and sort their indices by altitude,
lowest first. Every downhill neighbor's answer is then ready when I need it.
    A cell with no downhill move gets 0. Otherwise, every run starts with one
move to a lower neighbor, so I add 1 to the best of their runs. I take the
maximum over all cells because the skier can start anywhere.

python ski.py ski-inputs/ski_input1.txt
python ski.py ski-inputs/ski_input2.txt
python ski.py ski-inputs/ski_input3.txt
python ski.py ski-inputs/ski_input4.txt
python ski.py ski-inputs/ski_input5.txt
python ski.py ski-inputs/ski_input6.txt
python ski.py ski-inputs/ski_input7.txt
python ski.py ski-inputs/ski_input8.txt

Problem 2
   I fix the largest open crack. Suppose two cracks are open and I fix the
smaller now and the larger later. Swapping the repairs leaves the smaller
crack leaking in between. Both grow by one per turn, so less water comes in
each turn until the second repair. After that, the same cracks remain. With
the same drainage, the water stays at or below the level under the original
repair order.
   At time t, a crack's size is t - (arrival time - initial size). My min-heap
stores arrival time minus initial size, so its smallest key gives the
largest crack. The keys never change. After drainage, I add the number of
open cracks to the total leak in one step. When none are open, I jump to the
next arrival and subtract the whole gap's drainage, down to zero.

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

Problem 3 
    I check trails by increasing cost, keeping input order for ties. In my
union-find, each site starts as its own parent. I follow parent links to the
root, shortening the path as I go. Equal roots mean a path already connects
the endpoints, so adding the trail would make a cycle. For different roots,
I keep the trail and attach the smaller group to the larger one.
    My trail is a cheapest way out of its group. If a minimum spanning tree
containing my earlier choices skips this trail, its path between the
endpoints must leave the group another way. Swapping that crossing trail for
mine keeps the tree connected without raising its cost.
    Each accepted trail joins two groups, so I stop after n - 1 trails for n
sites. If I run out sooner, I print 'Cannot connect all sites'. In
park_input4.txt, no trail reaches Tower.

python kruskal.py park_resources/park_input1.txt
python kruskal.py park_resources/park_input2.txt
python kruskal.py park_resources/park_input3.txt
python kruskal.py park_resources/park_input4.txt
python kruskal.py park_resources/park_input5.txt
python kruskal.py park_resources/park_input6.txt
python kruskal.py park_resources/park_input7.txt
python kruskal.py park_resources/park_input8.txt
