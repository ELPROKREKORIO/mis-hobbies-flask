from flask import Flask, render_template_string

app = Flask(__name__)

@app.route("/hobbies")
def hobbies():
    mis_hobbies = ["Leer libros", "Jugar al fútbol", "Tocar la guitarra"]

    html = """
    <h1>Mis Hobbies</h1>
    <ul>
    {% for hobby in hobbies %}
        <li>{{ hobby }}</li>
    {% endfor %}
    </ul>
    """
    return render_template_string(html, hobbies=mis_hobbies)

if __name__ == "__main__":
    app.run(debug=True)
