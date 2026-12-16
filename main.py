from pyscript import document, display
# I first put my Python homepage here first
my_list = ["Swedish Chef", "Chiffon Swirl", "Francisca Sweets", "Gordon Ramsay", "Pinkie Pie"]

def check_result(e):
    first_name = document.getElementById("first_name").value.strip()
    last_name = document.getElementById("last_name").value.strip()
    message = document.getElementById("message")

    full_name = f"{first_name} {last_name}".strip()

    if not first_name or not last_name:
       message.innerHTML = "Please enter your name!"
    elif full_name in my_list:
       message.innerHTML = f"Congratulations {full_name}! You are now part of the Rainbow Catering Club."
    else:
        message.innerHTML = f"Sorry {full_name}, your name is not on the list."
#I have to combine the dictionaries so that it will be easier.
nonmetals = {
"H": {
    "Symbol" : "H",
    "Element" : "Hydrogen",
    "Atomic Number" : 1,
    "Atomic Mass" : 1.008
},
"O": {
    "Symbol" : "O",
    "Element" : "Oxygen",
    "Atomic Number" : 8,
    "Atomic Mass" : 15.999
},
"Cl": {
    "Symbol" : "Cl",
    "Element" : "Chlorine",
    "Atomic Number" : 17,
    "Atomic Mass" : 35.45
},
"Xe": {
    "Symbol" : "Xe",
    "Element" : "Xenon",
    "Atomic Number" : 54,
    "Atomic Mass" : 131.29
},
"Ne": {
    "Symbol" : "Ne",
    "Element" : "Neon",
    "Atomic Number" : 10,
    "Atomic Mass" : 20.18
}} #I added _form_ because the code might overwrite itself with the first check_result function.

def check_form_result(e):
    raw_input = document.getElementById("element_symbol").value
    element_symbol = raw_input.strip().capitalize()

    message = document.getElementById("message")
    
    #Here is the conditions if the input text is gone.
    if not element_symbol:
        message.innerHTML = "Please type a NONMETAL in the equation"

    elif element_symbol in nonmetals:
      data = nonmetals[element_symbol]
      message.innerHTML = (
        f"<b>Symbol</b> : {data['Symbol']}<br>"  
        f"<b>Element</b> : {data['Element']}<br>"
        f"<b>Atomic Number</b> : {data['Atomic Number']}<br>"
        f"<b>Atomic Mass</b> : {data['Atomic Mass']}"
    )
    else:
        message.innerHTML = "The chemical should be a <b><em>NONMETAL</em></b>!"
        #Ok, so what if the text input is not matching with a nonmetal?
   
grade7 = {"Alfredo Linguini","Cookie Monster", "Chiffon Swirl", "Della Wellington"}
grade8 = {"Hannah Cinnammon", "Luke Skywalker", "Pinkie Pie", "Quincy Santos", "Vanilla Webbie"}
grade9 = {"Benjamin Buttons", "Francisca Sweets", "Gordon Ramsay"}
grade10 = {"Abbie Sprinkles", "Emma Alonda", "Meekah Marquez"}

members = grade7.union(grade8, grade9, grade10)

def respond_output(event):
    first_name = document.getElementById("first_name").value.strip()
    last_name = document.getElementById("last_name").value.strip()
    full_name = f"{first_name} {last_name}".strip()

    members.symmetric_difference_update({full_name})
    members.discard("")
    
    output = document.getElementById("output")
    count = len(members)
    output.innerHTML = f"{", ".join(sorted(members))} + <br><b>Members</b>: {count}"
          