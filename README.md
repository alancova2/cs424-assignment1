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

## Task 3: Document the Evolution of Your Project

### Questions and data

I started with four questions about study spaces on campus. How crowded does each space get during the day? Do the spaces follow their posted noise rules? How does head count compare with how full a space feels? Does the mix of groups and solo people go with noise? When I looked at the real data in Assignment 2, two of them had to change. Each posted rule belongs to only one space, so I could describe the pattern but never say the rule caused it. I also never counted seats, so I switched to head count for the crowding question. I added a fifth question that became the center of the project: which space is the best bet for a quiet seat?

The data changed too. My first spreadsheet had mixed up labels, typos, an empty column, and times like 1:05 that could mean morning or afternoon. I wrote code/clean_data.py so anyone can rebuild the cleaned file from my original, and it adds a "round" column that groups visits I made around the same time. The details are in [assignment2.md](assignment2.md).

### How the visualization changed

My Assignment 1 sketches were mostly averages and colored boxes. ![Assignment 1 sketch](Sketch1.PNG) In Assignment 2, I built four different charts and dropped the ones that didn't answer a question. I kept the best bet bar chart, but it used a cutoff I had picked myself. I also wrote down some things I wanted but didn't build yet, sliders for the limits, hover details with my notes, and linked views.

In Assignment 3 I built the sliders and tested them against a static version. For this final version I built the rest of my list. The dot chart, the good bet bars, the time chart, and a table of my notes are now connected, so selecting dots in one place updates the others. The within space switch is new. Here's how the best bet chart changed:

<img width="1512" height="982" alt="Screenshot 2026-10-25 at 11 57 18 PM" src="https://github.com/user-attachments/assets/39482a6f-4549-4745-96cf-a4080dc8b76c" />

![Assignment 3 interactive version](figures/study_interactive.png)

![Final interface](figures/final_app.png)

### What the evaluation taught me

In my Assignment 3 study 12 people answered questions with a static grid and with the sliders. Accuracy was the same for both (71%), but people were faster with the sliders (37 seconds against 42) and said they were easier. I also made a mistake. Everyone used the static version first, so I can't tell how much of that speedup was just practice. The hardest question was comparing two limit settings, and only 58% got it right in both versions. That's why the final version prints the count on every bar and shades the good bet box on the dot chart.

### What the data showed me

My data changed what I believed twice. In Assignment 2 noise and group mix looked like my strongest link (0.81). The final interface showed that a lot of that came from the spaces being different from each other. Inside a single space, crowding was what went with noise (0.63). I also thought the Daley 4th Floor was a bad choice, since it was a good bet on only 2 of 6 visits. When I moved the crowding slider from 3 to 4, that jumped to 6 of 6, so the answer depends on how much of a crowd someone can handle. The question I couldn't settle is whether a posted rule makes a space quieter because each rule belongs to just one space.

## Task 4: Development Process and Individual Contributions

### Challenge 1: My selection kept disappearing

When I first built the dot chart, I could drag a box around some dots and the box showed up, but nothing else changed. The bars, the time chart, and the table acted like nothing was selected. This was the main thing the app had to do, and there was no error message to tell me what was wrong. I added a print line to see what the chart sent back to Streamlit. The selection arrived once and then came back empty on the next rerun:

```
EV {'points': [{'curve_number': 1, 'point_index': 0, ...}, ...]}
EV {'points': [], 'point_indices': [], 'box': [], 'lasso': []}
```

The cause was my own code. I was fading the unselected dots on the same chart, and every time the chart changed, Streamlit treated it as a new chart and threw the selection away. I tried saving the selection in st.session_state and rerunning but that just made it loop. What fixed it was never changing the dot chart because of its own selection. The dots now have a fixed opacity, and the other charts do the fading:

```python
marker=dict(color=COLORS[space], opacity=0.9, ...)
selected = selected_ids(event, point_lookup)
```

The cost is that you can only select on the dot chart. I wanted to brush the time chart too but gave that up so the selection would stay put. What I learned is that a chart in Streamlit can't change itself based on what you select in it, or the selection is gone.

### Challenge 2: Turning clicked dots back into visits

Once the selection worked I still had to know which visits were picked. Streamlit doesn't give back a visit ID. It gives a curve number and a point number, and each space is its own curve, so "curve 1, point 0" meant nothing to the bars or the table. I couldn't put the ID in customdata, since I was already using that for the hover text. So I built a lookup while drawing each space:

```python
for k, obs_id in enumerate(rows["obs_id"]):
    point_lookup[(n, k)] = obs_id
```

The jitter caused a second problem. I move dots a tiny bit so overlapping ones don't hide each other. Streamlit reruns the whole script on every click, and random jitter would move the dots each time and the selection wouldn't match what I could see. I fixed it by seeding the jitter with each visit's ID, a visit always lands in the same spot:

```python
data["jitter_x"] = [np.random.RandomState(i).uniform(-0.12, 0.12) for i in data["obs_id"]]
```

This still depends on the spaces being drawn in the same order, if I added a sixth space I'd have to check the lookup again. I learned to figure out how to get from "what the user clicked" back to "which row of my data" before building the chart not after.

### My contributions

I worked alone I collected the 30 observations, wrote the cleaning script, explored the data, ran the user study with 12 people, analyzed it, built the final interface, and wrote the reports. My commits are at [github.com/alancova2/cs424-assignment1/commits/main](https://github.com/alancova2/cs424-assignment1/commits/main).

