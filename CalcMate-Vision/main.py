import sympy as sp
import matplotlib.pyplot as plt
import numpy as np

def solve_and_explain(equation_str, variable='x'):
    """
    Takes a math string, solves it using Calculus, and visualizes the result.
    """
    print(f"\n--- CalcMate Vision AI Analysis ---")
    print(f"Input Problem: Integrate {equation_str} with respect to {variable}")

    # 1. Define the symbol
    x = sp.symbols(variable)

    # 2. Parse the input string into a SymPy expression
    try:
        expression = sp.sympify(equation_str)
    except sp.SympifyError:
        print("Error: Could not understand the math expression.")
        return

    # 3. Symbolic Integration (The "Math Engine")
    # This calculates the indefinite integral
    result = sp.integrate(expression, x)

    # 4. Generate the Explanation (Simulated AI Tutor)
    print("\n[Step 1] Identify the Function:")
    print(f"We are analyzing the function f(x) = {expression}")

    print("\n[Step 2] Apply Integration Rules:")
    print(f"The anti-derivative of {expression} is calculated using standard integration rules (Power Rule, Trig identities, etc.).")

    print("\n[Step 3] Final Solution:")
    print(f"∫ ({equation_str}) dx  =  {result} + C")

    # 5. Visualization (The "Vision" Part)
    print("\n[Step 4] Generating Graph...")
    plot_function(expression, result)

def plot_function(original_expr, integrated_expr):
    """
    Plots the original function vs the integrated function to visualize the relationship.
    """
    # Create a range of x values from -10 to 10
    x_vals = np.linspace(-10, 10, 400)
    
    # Convert SymPy expressions to numeric functions for plotting
    # We use 'numpy' as the backend for fast calculation
    f_original = sp.lambdify(sp.symbols('x'), original_expr, "numpy")
    f_integrated = sp.lambdify(sp.symbols('x'), integrated_expr, "numpy")

    # Calculate y values
    # We handle potential errors (like division by zero) by using a try-except block implicitly via numpy's handling or careful input
    try:
        y_orig = f_original(x_vals)
        y_int = f_integrated(x_vals)
    except Exception as e:
        print(f"Could not plot graph due to mathematical domain error: {e}")
        return

    plt.figure(figsize=(10, 6))
    
    # Plot Original Function
    plt.plot(x_vals, y_orig, label=f'Original: f(x)={original_expr}', color='blue', linestyle='--')
    
    # Plot Integrated Function
    plt.plot(x_vals, y_int, label=f'Integrated: F(x)={integrated_expr}', color='green', linewidth=2)
    
    # Styling the Graph
    plt.title("CalcMate Vision: Function Analysis")
    plt.xlabel("x")
    plt.ylabel("y")
    plt.axhline(0, color='black',linewidth=0.5)
    plt.axvline(0, color='black',linewidth=0.5)
    plt.grid(True, linestyle=':', alpha=0.6)
    plt.legend()
    
    # Show the graph window
    print("Displaying graph window...")
    plt.show()

# --- MAIN EXECUTION BLOCK ---
if __name__ == "__main__":
    # You can change this input to test different problems!
    # Try: "x**2", "sin(x)", "exp(x)", "1/x"
    user_input = "x**2 + sin(x)" 
    solve_and_explain(user_input)