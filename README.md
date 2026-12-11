# Assignment 4

## Task 1: Build Your Final Visual Analytics Interface

It shows my 30 visits in three ways. The dot chart puts each visit on a grid of noise and crowding, and bigger dots mean more people. The bar chart counts the good bet visits for each space, based on noise and crowding limits the person picks with two sliders. The time chart follows each space across my six rounds. At the bottom, a table shows the notes I wrote for whichever visits are selected.

The views work together. If you drag a box around some dots, the bar chart shows how many of those visits were good bets, the time chart fades every other visit, and the table fills in with my notes. The filters on the left (space, day, and time of day) change every view at once. You can also hover over any dot for details, and a button clears the selection.

The new part is a switch called "Compare within each space." It takes each space's own average out of noise and crowding. In Assignment 2, I found that noise and group mix were closely linked (0.81), but a lot of that came from the spaces being different from each other. With the switch on, you see how each visit compares to that space's usual. Inside a space, noise and crowding still rise together (about 0.6), which I couldn't see before.

![Final interface](figures/final_app.png)

![Final interface with a selection](figures/final_app_selected.png)

Two things from my Assignment 3 study changed this design. People were faster with the sliders than with the static grid (37 seconds on average against 42) and said they were easier, so the sliders stayed as the main control. The question about comparing two limit settings was the hardest one. Only 58% got it right in both versions. The static grid had its counts printed on it, which helped, so I wrote the count on every bar ("2 of 6") and added a shaded box on the dot chart that shows which visits pass the limits. In the Assignment 3 version, a person had to move a slider and remember what they saw. Now the box, the counts, and the visits are all on screen together.

![Assignment 3 interactive version](figures/study_interactive.png)
