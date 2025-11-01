# app.py
from flask import Flask, render_template, request, jsonify, redirect, url_for, flash
import json
import uuid
from datetime import datetime
import os
import base64
from werkzeug.utils import secure_filename

app = Flask(__name__)
app.secret_key = os.urandom(24)

# Configure upload folder
UPLOAD_FOLDER = 'static/uploads'
ALLOWED_EXTENSIONS = {'png', 'jpg', 'jpeg', 'gif', 'webp', 'pdf', 'txt', 'docx', 'doc'}
MAX_FILE_SIZE = 5 * 1024 * 1024  # 5MB

app.config['UPLOAD_FOLDER'] = UPLOAD_FOLDER
app.config['MAX_CONTENT_LENGTH'] = MAX_FILE_SIZE

# Create upload directory if it doesn't exist
os.makedirs(UPLOAD_FOLDER, exist_ok=True)

# ===================================================================
#                      THE FIX IS HERE
# ===================================================================
# Import our NeuronNexus components, including the new ColorDetectionModel
from neuron_nexus import (
    NeuronNexus, 
    TextClassificationModel, 
    SummarizationModel, 
    TextGenerationModel, 
    ImageRecognitionModel, 
    ColorDetectionModel,  # <-- ADDED THIS LINE
    ReasoningModel,
    OCRModel,
    ChunkingModel,
    EntityRecognitionModel,
    EntitySentimentModel,
    QuestionAnsweringModel,
    ReportGeneratorModel
)
# ===================================================================


# Initialize the NeuronNexus system
nexus = NeuronNexus()

# Register models with the system
nexus.register_model("text_classifier", TextClassificationModel())
nexus.register_model("summarizer", SummarizationModel())
nexus.register_model("text_generator", TextGenerationModel())
nexus.register_model("image_recognizer", ImageRecognitionModel())
nexus.register_model("color_detector", ColorDetectionModel()) # This line will now work
nexus.register_model("reasoning_model", ReasoningModel())
nexus.register_model("ocr_model", OCRModel())
nexus.register_model("chunking_model", ChunkingModel())
nexus.register_model("entity_recognition_model", EntityRecognitionModel())
nexus.register_model("entity_sentiment_model", EntitySentimentModel())
nexus.register_model("question_answering_model", QuestionAnsweringModel())
nexus.register_model("report_generator_model", ReportGeneratorModel())

# Define some pre-configured workflows
nexus.define_workflow("analyze_sentiment", [
    {"model": "text_classifier", "params": {"task": "sentiment"}}
])

nexus.define_workflow("summarize_and_generate", [
    {"model": "summarizer", "params": {}},
    {"model": "text_generator", "params": {"style": "professional"}}
])

# Define the executive briefing workflow
nexus.define_workflow("executive_briefing", [
    {"model": "ocr_model", "params": {}},
    {"model": "chunking_model", "params": {}},
    {"model": "entity_recognition_model", "params": {}},
    {"model": "entity_sentiment_model", "params": {}},
    {"model": "question_answering_model", "params": {}},
    {"model": "report_generator_model", "params": {}}
])

# UPDATE THE IMAGE ANALYSIS WORKFLOW
nexus.define_workflow("image_analysis", [
    {"model": "image_recognizer", "params": {}},
    {"model": "color_detector", "params": {}},
    {"model": "reasoning_model", "params": {"task": "interpret"}}
])

# Store for task history
task_history = []

def allowed_file(filename):
    return '.' in filename and \
           filename.rsplit('.', 1)[1].lower() in ALLOWED_EXTENSIONS

def get_image_base64(image_path):
    with open(image_path, "rb") as img_file:
        return base64.b64encode(img_file.read()).decode('utf-8')

@app.route('/')
def index():
    return render_template('index.html', workflows=nexus.workflows)

@app.route('/execute', methods=['POST'])
def execute_workflow():
    workflow_name = request.form.get('workflow')
    
    if not workflow_name:
        flash('Please select a workflow', 'error')
        return redirect(url_for('index'))
    
    try:
        # Handle different input types based on workflow
        if workflow_name == 'image_analysis':
            # Check if an image was uploaded
            if 'image_file' not in request.files or request.files['image_file'].filename == '':
                flash('Please upload an image for image analysis', 'error')
                return redirect(url_for('index'))
                
            image_file = request.files['image_file']
            
            if not allowed_file(image_file.filename):
                flash('Invalid file type. Please upload a valid image file.', 'error')
                return redirect(url_for('index'))
            
            # Save the uploaded image
            filename = secure_filename(image_file.filename)
            unique_filename = f"{uuid.uuid4().hex}_{filename}"
            image_path = os.path.join(app.config['UPLOAD_FOLDER'], unique_filename)
            image_file.save(image_path)
            
            # Get optional description
            description = request.form.get('image_description', '')
            
            # Convert image to base64 for display in results
            image_base64 = get_image_base64(image_path)
            
            # Create input data for the image recognition model
            input_data = {
                "image_path": image_path,
                "image_base64": image_base64,
                "description": description
            }
        else:
            # For non-image workflows, use text input
            input_data = request.form.get('input_data')
            if not input_data:
                flash('Please provide input data', 'error')
                return redirect(url_for('index'))
        
        # Execute the workflow
        result = nexus.execute_workflow(workflow_name, input_data)
        
        # Store the task in history
        task_id = str(uuid.uuid4())
        task = {
            'id': task_id,
            'workflow': workflow_name,
            'input': input_data,
            'result': result,
            'timestamp': datetime.now().strftime('%Y-%m-%d %H:%M:%S')
        }
        task_history.append(task)
        
        return render_template('result.html', task=task)
    except Exception as e:
        flash(f'Error executing workflow: {str(e)}', 'error')
        return redirect(url_for('index'))

@app.route('/custom_workflow', methods=['GET', 'POST'])
def custom_workflow():
    if request.method == 'GET':
        return render_template('custom_workflow.html', models=nexus.models)
    
    try:
        # Parse the custom workflow
        workflow_name = request.form.get('workflow_name')
        steps = []
        
        for i in range(int(request.form.get('num_steps', 1))):
            model_name = request.form.get(f'step_{i}_model')
            params = {}
            
            # Parse parameters
            param_str = request.form.get(f'step_{i}_params', '{}')
            if param_str:
                try:
                    params = json.loads(param_str)
                except json.JSONDecodeError:
                    flash(f'Invalid JSON in step {i+1} parameters', 'error')
                    return render_template('custom_workflow.html', models=nexus.models)
            
            steps.append({"model": model_name, "params": params})
        
        # Define the custom workflow
        nexus.define_workflow(workflow_name, steps)
        
        # Execute it if input data is provided
        input_data = request.form.get('input_data')
        if input_data:
            result = nexus.execute_workflow(workflow_name, input_data)
            
            # Store the task in history
            task_id = str(uuid.uuid4())
            task = {
                'id': task_id,
                'workflow': workflow_name,
                'input': input_data,
                'result': result,
                'timestamp': datetime.now().strftime('%Y-%m-%d %H:%M:%S')
            }
            task_history.append(task)
            
            return render_template('result.html', task=task)
        else:
            flash(f'Workflow "{workflow_name}" created successfully', 'success')
            return redirect(url_for('index'))
            
    except Exception as e:
        flash(f'Error creating custom workflow: {str(e)}', 'error')
        return render_template('custom_workflow.html', models=nexus.models)

@app.route('/history')
def history():
    return render_template('history.html', tasks=task_history)

@app.route('/about')
def about():
    return render_template('about.html')

@app.route('/api/workflows')
def api_workflows():
    return jsonify(list(nexus.workflows.keys()))

@app.route('/api/models')
def api_models():
    return jsonify(list(nexus.models.keys()))


# Add a new route for the executive briefing page
@app.route('/executive_briefing')
def executive_briefing():
    return render_template('executive_briefing.html')

# app.py (Update the generate_briefing route with better error handling)

@app.route('/generate_briefing', methods=['POST'])
def generate_briefing():
    try:
        if 'document_file' not in request.files:
            flash('No file part in the request', 'error')
            return redirect(url_for('executive_briefing'))
            
        document_file = request.files['document_file']
        
        if document_file.filename == '':
            flash('No file selected', 'error')
            return redirect(url_for('executive_briefing'))
        
        if not allowed_file(document_file.filename):
            flash('Invalid file type. Please upload a valid document file (PDF, TXT, DOCX, DOC).', 'error')
            return redirect(url_for('executive_briefing'))
        
        # Check file size
        document_file.seek(0, os.SEEK_END)
        file_size = document_file.tell()
        document_file.seek(0, os.SEEK_SET)
        
        if file_size > MAX_FILE_SIZE:
            flash('File too large. Please upload a file smaller than 5MB.', 'error')
            return redirect(url_for('executive_briefing'))
        
        # Save the uploaded document
        filename = secure_filename(document_file.filename)
        unique_filename = f"{uuid.uuid4().hex}_{filename}"
        document_path = os.path.join(app.config['UPLOAD_FOLDER'], unique_filename)
        document_file.save(document_path)
        
        # Create input data for the OCR model
        input_data = {
            "file_path": document_path,
            "filename": filename
        }
        
        # Execute the executive briefing workflow
        result = nexus.execute_workflow("executive_briefing", input_data)
        
        # Store the task in history
        task_id = str(uuid.uuid4())
        task = {
            'id': task_id,
            'workflow': 'Executive Briefing',
            'input': filename,
            'result': result,
            'timestamp': datetime.now().strftime('%Y-%m-%d %H:%M:%S')
        }
        task_history.append(task)
        
        return render_template('briefing_result.html', task=task)
    except Exception as e:
        flash(f'Error generating briefing: {str(e)}', 'error')
        return redirect(url_for('executive_briefing'))
    
    
if __name__ == '__main__':
    app.run(debug=True)