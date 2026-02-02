from js import document

def checkgrade(event):

    percent = float(document.getElementById("grade").value)

    if percent > 100 or percent < 0:
        status = "Enter a valid score."
    elif percent >= 90:
        status = f"Your score of {percent} is passing." 
    elif percent >= 75:
        status = f"Your score of {percent} is barely passing." 
    else:
        status = f"Your score of {percent} is failing." 
        

    document.getElementById("result").innerText = status