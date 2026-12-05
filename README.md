# TA Grading Queue Organizer (Merge Sort)

## Chosen Problem
I selected the **TA Grading Queue Organizer**. The application maintains a list of student assignment submissions and allows the user to add new ones. It organizes the queue chronologically by submission time so the TA can grade them in the exact order they were received.

## Chosen Algorithm
I implemented **Merge Sort**. Merge Sort is highly effective for this problem because it is a stable sorting algorithm with a guaranteed O(n log n) time complexity. This means if two students submit at the exact same time, their original queue order is preserved. It assumes the time inputs are formatted consistently (24-hour HH:MM strings) so they can be compared lexicographically. The app explicitly checks this precondition before sorting.

## Demo
![Demo Screenshot](screenshot.png)

## Problem Breakdown & Computational Thinking
* **Decomposition:** The problem was broken down into UI design (Gradio layout), input validation (checking time formats), the core sorting logic (splitting the list, merging the halves), and the output visualization (formatting the data array into readable text blocks).
* **Pattern Recognition:** The algorithm relies on the repeating pattern of halving the data list until single-element lists are reached, and then repeatedly applying the same "compare and merge" logic to stitch them back together.
* **Abstraction:** The UI hides the complex indexing and memory management of the arrays. The user only sees the "chunks" of data being merged at each step, filtering out the individual integer comparisons to make the process easy to follow for a non-expert.
* **Algorithm Design:**
  * **Input:** User enters ID, Time, and File.
  * **Process:** Data is validated -> appended to queue -> passed to `merge_sort_visual()` -> split recursively -> merged while tracking states.
  * **Output:** The Gradio interface displays the step-by-step merging process and the final sorted list.

**Flowchart:**

```mermaid
graph TD
    A[User Input] --> B{Is Time HH:MM?}
    B -- No --> C[Show Error Message]
    B -- Yes --> D[Append to Queue]
    D --> E[Split Queue in Halves]
    E --> F[Merge Chunks Chronologically]
    F --> G[Record State for UI]
    G -.-> F
    F --> H[Display Simulation Steps & Final List]
```

## Steps to Run
1. Install Python 3.8 or higher.
2. Install the required dependencies: `pip install -r requirements.txt`
3. Run the application locally: `python app.py`
4. Open the provided `localhost` or `127.0.0.1` link in your web browser.

## Render Link
[Insert your live Render link here once the build is successful]

## Testing
* **Typical Case:** Adding a submission with time `10:30` correctly placed it in the middle of the existing queue, and the simulation steps successfully printed the chunk merges.
* **Edge Case 1 (Empty Inputs):** Clicking submit with missing fields triggers the validation error: "All fields must be filled".
* **Edge Case 2 (Invalid Time Format):** Entering `3 PM` instead of `15:00` triggers the Regex validation error, preventing the app from crashing.
* **Edge Case 3 (Duplicate Times):** Tested two `09:15` submissions. Merge sort correctly handled them without errors, preserving them adjacent to one another.

## Author & AI Acknowledgment
* **Author:** [Type Your Name Here]
* **AI Use:** Used AI (Level 4) as a thought partner to structure the Gradio UI layout, draft the custom out-of-place Merge Sort implementation, troubleshoot deployment errors on Render, and format the Markdown README template.
