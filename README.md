# Assignment 4

## Task 1: Build Your Final Visual Analytics Interface

It shows my 30 visits in three ways. The dot chart puts each visit on a grid of noise and crowding, and bigger dots mean more people. The bar chart counts the good bet visits for each space, based on noise and crowding limits the person picks with two sliders. The time chart follows each space across my six rounds. At the bottom, a table shows the notes I wrote for whichever visits are selected.

The views work together. If you drag a box around some dots, the bar chart shows how many of those visits were good bets, the time chart fades every other visit, and the table fills in with my notes. The filters on the left (space, day, and time of day) change every view at once. You can also hover over any dot for details, and a button clears the selection.

The new part is a switch called "Compare within each space." It takes each space's own average out of noise and crowding. In Assignment 2, I found that noise and group mix were closely linked (0.81), but a lot of that came from the spaces being different from each other. With the switch on, you see how each visit compares to that space's usual. Inside a space, noise and crowding still rise together (about 0.6), which I couldn't see before.

![Final interface](figures/final_app.png)

![Final interface with a selection](figures/final_app_selected.png)

Two things from my Assignment 3 study changed this design. People were faster with the sliders than with the static grid (37 seconds on average against 42) and said they were easier, so the sliders stayed as the main control. The question about comparing two limit settings was the hardest one. Only 58% got it right in both versions. The static grid had its counts printed on it, which helped, so I wrote the count on every bar ("2 of 6") and added a shaded box on the dot chart that shows which visits pass the limits. In the Assignment 3 version, a person had to move a slider and remember what they saw. Now the box, the counts, and the visits are all on screen together.

![Assignment 3 interactive version](figures/study_interactive.png)

## Task 2: Investigate Your Data and Report Findings

### Finding 1: Inside one space, louder visits are the fuller ones

I wanted to know if noise comes from how many people are there or from which space it is. I turned on "Compare within each space," which takes each space's own average out of noise and crowding, and looked at the dot chart. The dots slope up from the bottom left to the top right. Without that switch noise and group mix look like the strongest link in my data (0.81), but most of that comes from the spaces being different from each other. The Daley 2nd Floor was a group-heavy 4 on all six visits and loud. The Daley 4th Floor was mostly solo and quiet. Once I take out each space's own average, the group link gets weaker (0.34, p = 0.06). Crowding is what stays strong. When a space was fuller than usual it was also louder than usual (0.63 for the occupancy rating, 0.56 for head count).

![Within-space view](figures/finding1_within_space.png)

The space you pick sets the starting noise level and how full it is pushes the noise up or down from there. I only have 30 visits, and a few spaces hardly changed (the 4th floor was a 1 every time), so these numbers lean on a few spaces. My crowding rating is also my own guess, I may have rated a full space as louder just because it felt that way.

### Finding 2: The library emptied out late on Tuesday, but not on Thursday afternoon

I wanted to see how crowds change over the day. I filtered to the two library floors and switched the time chart to head count. Both floors had 175 to 195 people on Tuesday morning and midday. At about 4:45pm on Tuesday they dropped to 55 (4th floor) and 90 (2nd floor). On Thursday at noon and at 3pm they were back up at 160 to 170, and on Friday at 9am they were at 125.

![Library head count by round](figures/finding2_library_time.png)

The Tuesday drop was big and it didn't happen again on Thursday afternoon. The problem is that I only have one late afternoon visit, and it was on Tuesday. I can't tell if the library empties out late in the day or if that Tuesday was just a quiet one. Both explanations look the same in my data.

### Finding 3: The best place for a quiet seat depends on how much crowding you'll put up with

I wanted to answer my main question which space is the best bet for a quiet seat. I set the noise limit to 2 and moved the crowding slider from 3 to 4 while watching the bars. With a crowding limit of 3, the CS Office Hours was a good bet on all 6 visits, the CS Lounge on 3, the Daley 4th Floor on 2, the Student Center Lounge on 2, and the Daley 2nd Floor on none. With a limit of 4, the Daley 4th Floor jumped to 6 of 6 and tied the CS Office Hours.

![Good bet counts at crowding 3](figures/finding3_crowd3.png)

![Good bet counts at crowding 4](figures/finding3_crowd4.png)

The CS Office Hours is the only space that is a good bet no matter where I set the limits. The 4th floor is the quietest place I visited (a 1 for noise every time) but also one of the fullest, with about 145 people on average. It's a great pick only if you can handle a crowd. The Student Center Lounge stayed at 2 of 6 because it was too loud not too full. I can't say if a quiet room would stay quiet with fewer people because the 4th floor was never empty.

### What my data couldn't answer

I couldn't tell if a posted rule makes a space quieter. The Daley 4th Floor is the only quiet zone, the Daley 2nd Floor is the only collaborative zone, and the other three have no rule. Each rule belongs to just one space, so any difference could come from the rule or from the space itself, like its layout, who studies there, or where it is. To answer it I'd need several spaces with each kind of rule or one space where the rule changed.

# Task 3: Document the Evolution of Your Project
