from pyscript import document

name= "Maia Therese E. Rodolfo" #string
age= 15 
h319ht= 143 
home = "Angeles City"
school = "OB Montessori Center"
count_ries= ["Italy", "France", "England" ]
dreams = "to pass all my subjects & finish school"

output = f"""
<p>Name: {name}</p>
<p>Age: {age} yrs old</p>
<p>Height: {h319ht}cm</p>
<p>Based in {home}</p>
<p>Goes to school at {school}</p>
<p>Countries I want to visit: {count_ries}</p>
<p> I dream {dreams}</p>


"""

document.querySelector("#output").innerHTML = output
