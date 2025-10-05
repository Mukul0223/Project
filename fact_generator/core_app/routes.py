from flask import Blueprint, render_template, request, redirect, url_for, current_app


bp = Blueprint('name', __name__)

@bp.route('/')
def index():
    return render_template('index.html')

# core_app/routes.py (Final version of this function)

@bp.route('/generate_fact', methods=['POST'])
def generate_fact():
    # 1. Retrieve the year
    year = request.form.get('year')
    
    # 2. Get the client
    client = current_app.client
    
    # 3. Build the prompt
    prompt = f"Give me one very interesting, random, and brief fact about the year {year}. Start directly with the fact and do not include the year in the response."

    # 4. Call the API and handle errors
    try:
        response = client.models.generate_content(
            model='gemini-2.5-flash',
            contents=prompt
        )
        fact = response.text
    except Exception as e:
        fact = f"An error occurred while generating the fact. Error: {e}"
        
    
    # 5. Re-render the template, passing the fact and the original year input
    # These variables (fact and input_year) are what the Jinja template in index.html uses!
    return render_template('index.html', fact=fact, input_year=year)