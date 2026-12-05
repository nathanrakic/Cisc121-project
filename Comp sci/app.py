import gradio as gr
import re

# Initial dataset
submission_queue = [
    {"student_id": "1004", "time": "14:30", "file": "assignment1.py"},
    {"student_id": "1001", "time": "09:15", "file": "code.py"},
    {"student_id": "1003", "time": "11:45", "file": "main.py"},
    {"student_id": "1002", "time": "08:00", "file": "script.py"}
]

def format_queue(arr):
    """Helper to format the queue for display."""
    return " | ".join([f"[{item['time']}] {item['student_id']}" for item in arr])

def merge_sort_visual(arr):
    """
    Custom implementation of Merge Sort that records the state of the 
    array at each merge step for visual simulation.
    """
    steps_log = []
    
    def merge(left, right):
        result = []
        i = j = 0
        
        # Compare times and merge
        while i < len(left) and j < len(right):
            if left[i]["time"] <= right[j]["time"]:
                result.append(left[i])
                i += 1
            else:
                result.append(right[j])
                j += 1
                
        # Append remaining elements
        while i < len(left):
            result.append(left[i])
            i += 1
        while j < len(right):
            result.append(right[j])
            j += 1
            
        return result

    def sort_and_track(sub_arr):
        if len(sub_arr) <= 1:
            return sub_arr
            
        mid = len(sub_arr) // 2
        left = sort_and_track(sub_arr[:mid])
        right = sort_and_track(sub_arr[mid:])
        
        merged = merge(left, right)
        # Record the chunk being merged for visualization
        steps_log.append(f"Merged chunk: {format_queue(merged)}")
        return merged

    final_sorted = sort_and_track(arr)
    return final_sorted, steps_log

def process_queue(new_id, new_time, new_file):
    """Handles UI inputs, validation, and triggers the sort."""
    global submission_queue
    
    # Input Validation (Edge Cases)
    if new_id or new_time or new_file:
        if not (new_id and new_time and new_file):
            return "⚠️ Error: All fields must be filled to add a new submission.", ""
        
        # Validate time format (HH:MM)
        if not re.match(r"^([01]\d|2[0-3]):([0-5]\d)$", new_time):
            return "⚠️ Error: Time must be in 24-hour HH:MM format (e.g., 14:30).", ""
            
        submission_queue.append({"student_id": new_id, "time": new_time, "file": new_file})
    
    # Perform algorithm
    sorted_queue, steps = merge_sort_visual(submission_queue.copy())
    
    # Build Visualization Output
    visual_output = "### 🔄 Merge Sort Simulation Steps\n\n"
    visual_output += f"**Initial Unsorted State:**\n{format_queue(submission_queue)}\n\n"
    
    for i, step in enumerate(steps):
        visual_output += f"**Step {i + 1}:** {step}\n"
        
    visual_output += "\n### ✅ Final Sorted Queue (by Submission Time)\n"
    for item in sorted_queue:
        visual_output += f"- **{item['time']}** | Student: {item['student_id']} | File: {item['file']}\n"
        
    # Update global queue to the sorted version for future additions
    submission_queue = sorted_queue
    
    return visual_output, "Submission processed successfully!"

# Gradio Interface
with gr.Blocks(theme=gr.themes.Soft()) as demo:
    gr.Markdown("# 📝 TA Grading Queue Organizer")
    gr.Markdown("Add new student submissions and watch **Merge Sort** organize them chronologically by time.")
    
    with gr.Row():
        with gr.Column():
            gr.Markdown("### Add New Submission")
            student_id = gr.Textbox(label="Student ID", placeholder="e.g., 1005")
            sub_time = gr.Textbox(label="Submission Time (HH:MM)", placeholder="e.g., 16:45")
            file_name = gr.Textbox(label="File Name", placeholder="e.g., hw2.py")
            submit_btn = gr.Button("Add & Sort Queue", variant="primary")
            status_text = gr.Markdown()
            
        with gr.Column():
            gr.Markdown("### Queue Status & Algorithm Visualization")
            output_display = gr.Markdown("Click the button to view the sorted queue and algorithm steps.")
            
    submit_btn.click(
        fn=process_queue, 
        inputs=[student_id, sub_time, file_name], 
        outputs=[output_display, status_text]
    )

if __name__ == "__main__":
    demo.launch()