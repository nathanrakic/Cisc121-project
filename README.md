# \# TA Grading Queue Organizer (Merge Sort)

# 

# \## Chosen Problem

# I selected the TA Grading Queue Organizer. The application maintains a list of student assignment submissions and allows the user to add new ones. It organizes the queue chronologically by submission time so the TA can grade them in the exact order they were received.

# 

# \## Chosen Algorithm

# I implemented Merge Sort. Merge Sort is highly effective for this problem because it is a stable sorting algorithm with a guaranteed $O(n \\log n)$ time complexity. This means if two students submit at the exact same time, their original queue order is preserved. It assumes the time inputs are formatted consistently (24-hour HH:MM strings) so they can be compared lexicographically. The app explicitly checks this precondition before sorting.

# 

# \## Demo 

# (Insert a screenshot or GIF of your Gradio app running here)

# 

# \## Problem Breakdown \& Computational Thinking

# \* \*\*Decomposition:\*\* The problem was broken down into UI design (Gradio layout), input validation (checking time formats), the core sorting logic (splitting the list, merging the halves), and the output visualization (formatting the data array into readable text blocks).

# \* \*\*Pattern Recognition:\*\* The algorithm relies on the repeating pattern of halving the data list until single-element lists are reached, and then repeatedly applying the same "compare and merge" logic to stitch them back together.

# \* \*\*Abstraction:\*\* The UI hides the complex indexing and memory management of the arrays. The user only sees the "chunks" of data being merged at each step, filtering out the individual integer comparisons to make the process easy to follow for a non-expert.

# \* \*\*Algorithm Design:\*\* 

# &#x20; - \*\*Input:\*\* User enters ID, Time, and File.

# &#x20; - \*\*Process:\*\* Data is validated -> appended to queue -> passed to `merge\_sort\_visual()` -> split recursively -> merged while tracking states.

# &#x20; - \*\*Output:\*\* The Gradio interface displays the step-by-step merging process and the final sorted list.

# 

# \*\*Flowchart:\*\*

# ```text

# \[User Input] --> (Is Time HH:MM?) --No--> \[Show Error Message]

# &#x20;      |

# &#x20;     Yes

# &#x20;      |

# \[Append to Queue] --> \[Split Queue in Halves Recursively] --> \[Merge Chunks Chronologically]

# &#x20;      |                                                              |

# &#x20;      <------------------ \[Record State for UI] <--------------------

# &#x20;      |

# \[Display Simulation Steps \& Final List]

