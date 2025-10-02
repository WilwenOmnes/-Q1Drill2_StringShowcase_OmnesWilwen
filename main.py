from pyscript import when, display, document

@when("click", "#submit-btn")
def show_message(event):
    output_div = document.querySelector("#output")

    if output_div.innerText.strip():
        output_div.innerText = ""
        return

    name = document.querySelector("#name").value.strip() or "—"
    age = document.querySelector("#age").value.strip() or "—"
    school = document.querySelector("#school").value.strip() or "—"
    birthday = document.querySelector("#birthday").value.strip() or "—"
    hobby = document.querySelector("#hobby").value.strip() or "—"

    message = f"""👤 Student Profile
    Name     : {name}
    Age      : {age}
    School   : {school}
    Birthday : {birthday}
    Hobby    : {hobby}

    ✏️ Notes:
    {name} is {age} years old, studies at {school}, was born on {birthday}, 
    and enjoys {hobby}.
    """

    display(message, target="output")