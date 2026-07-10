from flask import Flask

app = Flask(__name__)

skills = ['C', 'Python', 'Ruby', 'JavaScript', 'SQL']

students = {1: "Cəlal", 2: "Leyla", 3: "Aysel", 4: "Aysu", 5: "Elcan"}


@app.route('/')
def Welcome():
    return "Welcome to My Portfolio"

@app.route('/about')
def About():
    return "Aspiring Software Developer!"

@app.route('/skills')
def Skills():
    html_content = "<h1>My skills</h1>"
    html_content += "<ul>"
    
    for i in skills:
        html_content += f"<li>{i}</li>"
    
    html_content += "</ul>"
    
    return html_content

@app.route('/profile/<username>')
def Profile(username):
    return f"Welcome {username}!"

@app.route('/student/<int:id>')
def Student_Id(id):
    try:
        return students[id]
    except KeyError:
        return "Student Not Found"


app.run(debug=True)
    

        
        