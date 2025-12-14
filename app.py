from flask import Flask, render_template, request

app = Flask(__name__)

@app.route('/', methods=['GET', 'POST'])
def resume_form():
    if request.method == 'POST':
        # Get data from form
        name = request.form.get('name')
        email = request.form.get('email')
        phone = request.form.get('phone')
        education = request.form.get('education')
        experience = request.form.get('experience')
        skills = request.form.get('skills')

    
        return render_template('resume.html',
                               name=name,
                               email=email,
                               phone=phone,
                               education=education,
                               experience=experience,
                               skills=skills)
    
    # Render form for input if GET request
    return render_template('form.html')

if __name__ == '__main__':
    app.run(debug=True, port=5000)
