import gradio as gr

location_and_number = [
    ("A", 5),
    ("B", 3),
    ("C", 8),
    ("D", 2),]

steps = []
visualization_steps = []
which_steps = 0

def validate(location_and_number):
    if len(location_and_number) == 0 :
                #print("Error: Data is empty")
                return False, "Error: Data is empty"
    for i in range(len(location_and_number)):
        
        if len(location_and_number[i]) != 2 :
            #print("Error: Missing Stop name or Number of people at:", location_and_number[i])
            return False, "Error: Missing Stop name or Number of people at: ", (location_and_number[i])
        elif not isinstance(location_and_number[i][1], int) and not isinstance(location_and_number[i][1], float):
            #print("Error: Number of people is not an integer at:", location_and_number[i])
            return False, "Error: Number of people is not an integer at: ", (location_and_number[i])
        elif location_and_number[i][1] < 0 :
            #print("Error: Number of people is negative at:", location_and_number[i])
            return False, "Error: Number of people is negative at: ", (location_and_number[i])
        elif location_and_number[i][1] %1 != 0 :
            #print("Error: Number of people is not a whole number at:", location_and_number[i])
            return False, "Error: Number of people is not a whole number at: ", (location_and_number[i])
        elif location_and_number[i][0].strip() == "":
            print("Error: Stop name is empty at:", location_and_number[i])
            return False, "Error: Stop name is empty at: ", (location_and_number[i])
    return True, "Valid input", location_and_number

def merge(list_1, list_2):
    list_m = [] # The merged list
    i = 0
    j = 0
    #print("Comparing:", list_1, list_2)
    steps.append(("Comparing:", list_1, list_2))
    while i < len(list_1) and j < len(list_2):
        #print("comparing:", list_1[i], list_2[j])
        steps.append(("comparing:", list_1[i], list_2[j]))
        if list_1[i][1] <= list_2[j][1]:
            list_m.append(list_1[i])
            i += 1
        else:
            list_m.append(list_2[j])
            j += 1
        #print("Merging:", list_m)
        steps.append(("Merging  :", list_m.copy()))
    while i < len(list_1):
        list_m.append(list_1[i])
        i += 1
        #print("Merged   :", list_m)
        steps.append(("Merged   :", list_m.copy()))
    while j < len(list_2):
        list_m.append(list_2[j])
        j += 1
        #print("Merged   :", list_m)
        steps.append(("Merged   :", list_m.copy()))
    return list_m

def sort(location_and_number):
    n = len(location_and_number)
    if n < 2:
        return(location_and_number)
    else:
        left = location_and_number[:n//2]
        right = location_and_number[n//2:]
        #print("Splitting:", left, right)
        steps.append(("Splitting:", left, right))
        return merge(sort(left), sort(right))

def visualize(steps):
    for step in steps:
        if step[0].strip() == "Splitting:":
            visualization_steps.append(("🔴Splitting:", step[1], "✂️", step[2]))
        elif step[0].strip() == "Comparing:":
            visualization_steps.append(("🟠Comparing:", step[1], "🆚", step[2]))
        elif step[0].strip() == "comparing:":
            visualization_steps.append(("🟠comparing:", step[1], "🆚", step[2]))
        elif step[0].strip() == "Merging  :":
            visualization_steps.append(("🟢Merging  :", step[1], "➕"))
        elif step[0].strip() == "Merged   :":
            visualization_steps.append(("🟢Merged   :", step[1], "✅"))
    return visualization_steps

def driver(location_and_number):
    steps.clear()
    visualization_steps.clear()
    is_valid, message, validated_data = validate(location_and_number)
    if not is_valid:
        #print(message,validated_data)
        return [], message, validated_data, [], 0, ""
    else:
        result = sort(location_and_number)
        visualized = visualize(steps)
        #print("Steps:")
        #for step in steps:
            #print(step)
        #print(result[-1])
        
        history = ""
        for step in steps:
            history += str(step) + "\n"
        return result, result[-1], history, visualized, 0, visualized[0] if visualized else "Sorting complete."
#driver(location_and_number)

def next_step(visualization, i):
    if len(visualization) == 0:
        return "", 0

    if i < len(visualization) - 1:
        i += 1
    return visualization[i], i

def last_step(visualization, i):
    if len(visualization) == 0:
        return "", 0

    if i > 0:
        i -= 1
    return visualization[i], i

with gr.Blocks() as demo:
    saved_visualization = gr.State([])
    gr.Markdown("# Queen's Shuttle Stop Crowd Ranking App")
    gr.Markdown("Visualizing Merge Sort in a real-world application.")
    def add_stop(name, count, data):
        data.append([name, count])
        return data, "", None
    def remove_stop(data):
        if len(data) > 0:
            data.pop()
        return data
    def submit(data):
        result, ranking, steps, visualized = driver(data)
        return result, ranking, steps, visualized[which_steps]
    
    with gr.Row():
        with gr.Column():
            with gr.Row():
                name = gr.Textbox(label="Stop Name", value=None, placeholder="Enter Stop Name")
                count = gr.Number(label="Crowd Count", value=None, placeholder="Enter Crowd Count")
            with gr.Column():
                with gr.Row():
                    add = gr.Button("+ Add Stop")
                    remove = gr.Button("- Remove Last")
                
                table = gr.Dataframe(
                        headers=["Stop Name", "Crowd Count"],
                        type="array",
                        interactive=False)
                Submit = gr.Button("Submit")
        with gr.Column():
            index = gr.State(0)
            Visualization = gr.Textbox(label="Sorting Visualization")#, lines=1, max_lines=20, interactive=False)
            with gr.Row():
                Last = gr.Button("Last Step")
                Next = gr.Button("Next Step")
            results = gr.Dataframe(
                    headers=["Stop Name", "Crowd Count"],
                    type="array",
                    interactive=False)
            Recommended_Stop = gr.Textbox(label="Ranking Result")
            History = gr.Textbox(label="Steps", lines=10, max_lines=20, interactive=False)
            
    add.click(
        fn=add_stop,
        inputs=[name, count, table],
        outputs=[table, name, count])
    remove.click(
        fn=remove_stop,
        inputs=[table],
        outputs=table)
    Submit.click(
        fn=driver,
        inputs=[table],
        outputs=[results, Recommended_Stop, History, saved_visualization, index, Visualization])
    Next.click(
        fn=next_step,
        inputs=[saved_visualization, index],
        outputs=[Visualization, index])
    Last.click(
        fn=last_step,
        inputs=[saved_visualization, index],
        outputs=[Visualization, index])

import os

demo.launch(
    server_name="0.0.0.0",
    server_port=int(os.environ.get("PORT", 7860))
)
