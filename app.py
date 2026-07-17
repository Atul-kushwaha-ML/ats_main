import os
from flask import Flask, render_template, request, flash
from werkzeug.utils import secure_filename
from pipeline.pipeline import ATSPipeline

app = Flask(__name__)
app.config['SECRET_KEY'] = 'ats-analyzer-no-db-key'

UPLOAD_FOLDER = 'uploads'
app.config['UPLOAD_FOLDER'] = UPLOAD_FOLDER
os.makedirs(UPLOAD_FOLDER, exist_ok=True)

pipeline = ATSPipeline()

@app.route('/')
def index():
    return render_template('landing.html')

@app.route('/analyzer', methods=['GET', 'POST'])
def analyzer():
    result = None

    if request.method == 'POST':
        if 'resume' not in request.files:
            flash('No file part', 'danger')
            return render_template('analyzer.html', result=result)
        
        file = request.files['resume']
        job_description = request.form.get('job_description')

        if file.filename == '' or not job_description:
            flash('Please upload a file and enter a job description', 'danger')
            return render_template('analyzer.html', result=result)

        if file:
            filename = secure_filename(file.filename)
            file_path = os.path.join(app.config['UPLOAD_FOLDER'], filename)
            file.save(file_path)

            try:
                # Running the ultra-fast pipeline
                result = pipeline.analyze(file_path, job_description)
                flash('Analysis Completed successfully!', 'success')
            except Exception as e:
                flash(f'Error during analysis: {str(e)}', 'danger')
            finally:
                if os.path.exists(file_path):
                    os.remove(file_path)

    return render_template('analyzer.html', result=result)

if __name__ == '__main__':
    app.run(debug=True)