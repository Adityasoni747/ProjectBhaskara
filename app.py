from flask import Flask, render_template, request
from sympy import symbols, diff, integrate, simplify, latex, sympify

app = Flask(__name__)

@app.route('/', methods=['GET', 'POST'])
def home():
    solution = ""
    latex_sol = ""
    error = ""
    input_expr = ""
    
    if request.method == 'POST':
        operation = request.form.get('operation')
        expression = request.form.get('expression')
        input_expr = expression

        try:
            x = symbols('x')
            
            # --- Smart Cleaning (Student friendly) ---
            # Agar galti se '^' likha hai to usko python ke '**' me badal dega
            # Example: sin^2(x) ko theek se parse karne ke liye simple cleaning
            clean_expr = expression.replace('^', '**').replace(' ', '')
            
            # String ko Math Expression me convert karna
            expr = sympify(clean_expr)
            
            if operation == 'diff':
                # Avkalan (Differentiation)
                result = diff(expr, x)
                latex_sol = f"\\frac{{d}}{{dx}} ({expression}) = " + latex(result)
                solution = str(result)
            
            elif operation == 'integrate':
                # Samakalan (Integration)
                result = integrate(expr, x)
                latex_sol = f"\\int ({expression}) \\, dx = " + latex(result) + " + C"
                solution = str(result)
            
            elif operation == 'trig':
                # Trigonometry & Simplification (Class 11th formulas)
                result = simplify(expr)
                latex_sol = "Simplified: " + latex(result)
                solution = str(result)

        except Exception as e:
            error = "Invalid Syntax! Krupaya brackets check karein. (e.g. sin(x))"

    return render_template('index.html', solution=solution, latex_sol=latex_sol, error=error, input_expr=input_expr)

if __name__ == '__main__':
    # host='0.0.0.0' ka matlab hai ye mobile par bhi chalega
    app.run(debug=True, host='0.0.0.0')