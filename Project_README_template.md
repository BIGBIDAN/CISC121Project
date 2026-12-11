# Project Title
    Queen's Shuttle Stop Crowd Ranking App
## Chosen Problem (1-2 sentences) 
    Shuttle Stop Crowd Ranking Problem: Sort and find out which Shuttle Stop has most Crowd Count to send extra Shuttle
## Chosen Algorithm (name + why it fits)
    Merge Sort: This Algorithm has a efficient time complexity of O(n log n), it's easire to visualize to show user, I personally know this sort better than quick sort
## Demo (video/gif/screenshot of at least one run)
### Demo ![Demo](./ProjectScreenShots/Demo.mp4)
    the demo video is to big to show up here, please to check under the ProjectScreenShots file

## Problem Breakdown & Computational Thinking (include a flowchart + the 4 pillars as brief bullets)
    Decomposition: Receive site information, verify its validity and usability, perform sorting using an algorithm—visualizing the process along the way—and present the final result.

    Pattern Recognition: During the merge sort process, three recurring actions take place: repeatedly splitting the data into sublists, comparing the element from the sublist, and merge them in sorted ordered.

    Abstraction: Display shuttle stop names and their corresponding crowd counts (e.g., number of people), show the sorting process and ongoing comparisons, while hiding specific function names and underlying logical checks.

    Algorithm Design: Receive shuttle stop data and use a validation function to ensure it is fully usable; if not, output an error. If valid, apply the ascending order merge sort algorithm: recursively split the list (containing shuttle stop names and crowd counts) until individual elements remain. Compare these elements, merge them back together in sorted order, and finally, identify and output the shuttle stop name with the highest crowd counts from the sorted list.
### FlowChart ![FlowChart](./ProjectScreenShots/FlowChart.png)

## Steps to Run (local) + requirements.txt 
    Run Locally
        Download or clone this GitHub repository.
        Open the project folder in VS Code.
        Open the terminal and install the required library using pip install -r requirements.txt.
        Run the program using python app.py.
        Open the local URL displayed in the terminal.
    How to Use
        Enter the shuttle stop name and crowd count.
        Click Add to add the data to the table.
        Click Remove to remove unwanted data.
        Click Submit to perform Merge Sort.
        Check the ranking result and the recommended shuttle stop.
        Use the Next and Last buttons to view the sorting process step by step.
    Run Online
        Open the Render link below to use the application without installing Python or Gradio.
## Render Link
### https://cisc121project.onrender.com

## Testing (what you tried + edge cases) 

### Normal ![Normal](./ProjectScreenShots/Normal.png)
### Decimal ![Decimal](./ProjectScreenShots/Decimal.png)
### duplicate ![duplicate](./ProjectScreenShots/duplicate.png)
### Empty_Data ![Empty_Data](./ProjectScreenShots/Empty_Data.png)
### Float_Not_Decimal ![Float_Not_Decimal](./ProjectScreenShots/Float_Not_Decimal.png)
### Negative ![Negative](./ProjectScreenShots/Negative.png)
### No_Name ![No_Name](./ProjectScreenShots/No_Name.png)
### Not_Number ![Not_Number](./ProjectScreenShots/Not_Number.png)
### One_Zero ![One_Zero](./ProjectScreenShots/One_Zero.png)
### Reverse ![Reverse](./ProjectScreenShots/Reverse.png)
### Single ![Single](./ProjectScreenShots/Single.png)
### Sorted ![Sorted](./ProjectScreenShots/Sorted.png)

## Author & Acknowledgment (sources + AI use, if any) !!!!!
    ChatGPT: https://chatgpt.com/share/6b1c726d-ebd0-83ea-9674-8ff4c16de110
    Lecture W10L1: https://onq.queensu.ca/d2l/le/content/1200858/viewContent/7170278/View
