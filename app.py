from flask import Flask, render_template, flash, redirect, url_for
from forms import EnrollmentForm

app = Flask(__name__)
app.config['SECRET_KEY'] = 'your_secret_key'

@app.route('/', methods=['GET', 'POST'])
def enroll():
    form = EnrollmentForm()
    if form.validate_on_submit():
        flash(f"Hi {form.name.data}, you enrolled in {form.course.data}", "success")
        return redirect(url_for('enroll'))
    return render_template('enroll.html', form=form)

if __name__ == '__main__':
    app.run(debug=False)
