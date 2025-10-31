from flask import Flask, render_template, redirect, url_for, send_from_directory
import analysis
import os

app = Flask(__name__)

@app.route('/')
def landing():
    return render_template('landing.html')

@app.route('/run-analysis')
def run_analysis():
    analysis.run_analysis()
    return redirect(url_for('results'))

@app.route('/results')
def results():
    return render_template('index.html')

@app.route('/visuals/<path:filename>')
def visuals(filename):
    return send_from_directory(os.path.join(app.root_path, 'visuals'), filename)

@app.route('/download/<filename>')
def download_plot(filename):
    return send_from_directory(os.path.join(app.root_path, 'visuals'), filename, as_attachment=True)

if __name__ == '__main__':
    app.run(debug=True)
