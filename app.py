from flask import Flask
app = Flask(__name__)

@app.route('/agenda')
def agenda():
    materias = {
        "Lunes": "Matemática",
        "Martes": "Lengua",
        "Miércoles": "Ciencias",
        "Jueves": "Historia",
        "Viernes": "Inglés",
        "Sábado": "Deporte"

    }
    html = "<h1>Agenda Semanal</h1><table border='1'>"
    for dia, materia in materias.items():
        html += f"<tr><td>{dia}</td><td>{materia}</td></tr>"
    html += "</table>"
    return html

if __name__ == '__main__':
    app.run(debug=True)
