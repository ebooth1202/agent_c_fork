"""
Math Toolset for Agent C - Providing advanced mathematical calculation functionality
"""

import io
from base64 import b64encode
from typing import List, Optional, Dict, Any, Literal, TYPE_CHECKING

from agent_c.tools.tool_decorator import agentc_tool
from agent_c.tools.tool_source import ToolSource
from agent_c.agent_runtimes.models.dependency_spec import DependencySpec

if TYPE_CHECKING:
    from agent_c.interfaces.base_context import AbstractInteractionContext

# Just-in-time imports for heavy dependencies
def _import_numpy():
    """Import numpy with error handling."""
    try:
        import numpy as np
        return np
    except ImportError:
        raise ImportError("numpy is required for math tools. Install with: pip install numpy")

def _import_scipy():
    """Import scipy with error handling."""
    try:
        from scipy import integrate, optimize, stats
        return integrate, optimize, stats
    except ImportError:
        raise ImportError("scipy is required for math tools. Install with: pip install scipy")

def _import_sympy():
    """Import sympy with error handling."""
    try:
        import sympy as sp
        return sp
    except ImportError:
        raise ImportError("sympy is required for math tools. Install with: pip install sympy")

def _import_matplotlib():
    """Import matplotlib with error handling."""
    try:
        import matplotlib.pyplot as plt
        return plt
    except ImportError:
        raise ImportError("matplotlib is required for math tools. Install with: pip install matplotlib")


class MathTools(ToolSource):
    """
    Empowers your agent with comprehensive mathematical capabilities to solve complex problems, perform
    calculations, create visualizations, and analyze data. Your agent can handle everything from basic
    arithmetic to advanced calculus, statistics, and create visual graphs to help you understand
    mathematical concepts and results.
    """
    name = "math"
    
    dependencies = [
        DependencySpec(package="numpy", spec=">=1.20.0"),
        DependencySpec(package="scipy", spec=">=1.7.0"),
        DependencySpec(package="sympy", spec=">=1.9"),
        DependencySpec(package="matplotlib", spec=">=3.3.0"),
    ]

    # ------ Basic Math Tools ------
    
    @agentc_tool()
    async def evaluate_expression(self, expression: str) -> str:
        """
        Safely evaluate mathematical expressions using standard operators and math functions.
        
        Args:
            expression: Mathematical expression string, e.g., "2 * (3 + 4) ** 2"
        """
        from agent_c_tools.tools.math.safe_eval import safe_eval
        
        if not expression:
            return "ERROR: expression parameter is required"
        
        try:
            result = safe_eval(expression)
            return str(result)
        except Exception as e:
            return f"ERROR: {str(e)}"
    
    @agentc_tool()
    async def calculate(
        self,
        a: float,
        operation: Literal["add", "subtract", "multiply", "divide", "power"],
        b: float
    ) -> str:
        """
        Perform basic arithmetic operations between two numbers.
        
        Args:
            a: First number
            operation: Operation type: add, subtract, multiply, divide, or power
            b: Second number
        """
        try:
            if operation == "add":
                result = a + b
            elif operation == "subtract":
                result = a - b
            elif operation == "multiply":
                result = a * b
            elif operation == "divide":
                if b == 0:
                    return "ERROR: Divisor cannot be zero"
                result = a / b
            elif operation == "power":
                result = a ** b
            else:
                return f"ERROR: Unsupported operation: {operation}"
            
            return str(result)
        except Exception as e:
            return f"ERROR: {str(e)}"
    
    # ------ Symbolic Computation Tools ------
    
    @agentc_tool()
    async def differentiate(
        self,
        expression: str,
        variable: str,
        order: int = 1
    ) -> str:
        """
        Calculate the derivative of a function symbolically.
        
        Args:
            expression: Function expression, e.g., "x**2 + 2*x"
            variable: Differentiation variable, e.g., "x"
            order: Order of the derivative, default is 1
        """
        sp = _import_sympy()
        
        try:
            x = sp.Symbol(variable)
            expr = sp.sympify(expression)
            result = sp.diff(expr, x, order)
            return str(result)
        except Exception as e:
            return f"ERROR: {str(e)}"
    
    @agentc_tool()
    async def integrate_symbolic(
        self,
        expression: str,
        variable: str,
        lower_bound: Optional[str] = None,
        upper_bound: Optional[str] = None
    ) -> str:
        """
        Calculate the integral of a function symbolically.
        
        Args:
            expression: Function expression, e.g., "x**2 + 2*x"
            variable: Integration variable, e.g., "x"
            lower_bound: Lower bound of integration (optional, for definite integral)
            upper_bound: Upper bound of integration (optional, for definite integral)
        """
        sp = _import_sympy()
        
        try:
            x = sp.Symbol(variable)
            expr = sp.sympify(expression)
            
            if lower_bound is not None and upper_bound is not None:
                # Definite integral
                lower = sp.sympify(lower_bound)
                upper = sp.sympify(upper_bound)
                result = sp.integrate(expr, (x, lower, upper))
            else:
                # Indefinite integral
                result = sp.integrate(expr, x)
            
            return str(result)
        except Exception as e:
            return f"ERROR: {str(e)}"
    
    @agentc_tool()
    async def integrate_numeric(
        self,
        expression: str,
        lower_bound: float,
        upper_bound: float
    ) -> str:
        """
        Numerically calculate a definite integral using numerical integration.
        
        Args:
            expression: Function expression, e.g., "x**2 + 2*x"
            lower_bound: Lower bound of integration
            upper_bound: Upper bound of integration
        """
        from agent_c_tools.tools.math.safe_eval import create_safe_function
        integrate, _, _ = _import_scipy()
        
        try:
            f = create_safe_function(expression)
            result, error = integrate.quad(f, lower_bound, upper_bound)
            return str(result)
        except Exception as e:
            return f"ERROR: {str(e)}"
    
    @agentc_tool()
    async def solve_equation(self, equation: str, variable: str) -> str:
        """
        Solve an equation symbolically.
        
        Args:
            equation: Equation expression, e.g., "x**2 - 4 = 0" or "x**2 - 4"
            variable: Variable to solve for, e.g., "x"
        """
        sp = _import_sympy()
        
        try:
            x = sp.Symbol(variable)
            # Handle cases containing an equals sign
            if "=" in equation:
                left, right = equation.split("=", 1)
                left = sp.sympify(left.strip())
                right = sp.sympify(right.strip())
                expr = left - right
            else:
                expr = sp.sympify(equation)
            
            solutions = sp.solve(expr, x)
            return str(solutions)
        except Exception as e:
            return f"ERROR: {str(e)}"
    
    @agentc_tool()
    async def solve_system(self, equations: List[str], variables: List[str]) -> str:
        """
        Solve a system of equations symbolically.
        
        Args:
            equations: List of equations, e.g., ["x + y = 10", "2*x - y = 5"]
            variables: List of variables, e.g., ["x", "y"]
        """
        sp = _import_sympy()
        
        try:
            # Create symbolic variables
            syms = [sp.Symbol(v) for v in variables]
            
            # Process equations
            exprs = []
            for eq in equations:
                if "=" in eq:
                    left, right = eq.split("=", 1)
                    left = sp.sympify(left.strip())
                    right = sp.sympify(right.strip())
                    exprs.append(left - right)
                else:
                    exprs.append(sp.sympify(eq))
            
            # Solve
            solutions = sp.solve(exprs, syms)
            return str(solutions)
        except Exception as e:
            return f"ERROR: {str(e)}"
    
    @agentc_tool()
    async def simplify_expression(self, expression: str) -> str:
        """
        Simplify an algebraic expression.
        
        Args:
            expression: Expression to simplify, e.g., "(x + 1)**2 - (x - 1)**2"
        """
        sp = _import_sympy()
        
        try:
            expr = sp.sympify(expression)
            result = sp.simplify(expr)
            return str(result)
        except Exception as e:
            return f"ERROR: {str(e)}"
    
    @agentc_tool()
    async def expand_expression(self, expression: str) -> str:
        """
        Expand an algebraic expression.
        
        Args:
            expression: Expression to expand, e.g., "(x + 1)**2"
        """
        sp = _import_sympy()
        
        try:
            expr = sp.sympify(expression)
            result = sp.expand(expr)
            return str(result)
        except Exception as e:
            return f"ERROR: {str(e)}"
    
    @agentc_tool()
    async def factor_expression(self, expression: str) -> str:
        """
        Factor an algebraic expression.
        
        Args:
            expression: Expression to factor, e.g., "x**2 - 4"
        """
        sp = _import_sympy()
        
        try:
            expr = sp.sympify(expression)
            result = sp.factor(expr)
            return str(result)
        except Exception as e:
            return f"ERROR: {str(e)}"
    
    # ------ Numerical Optimization Tools ------
    
    @agentc_tool()
    async def find_minimum(
        self,
        expression: str,
        lower_bound: float,
        upper_bound: float
    ) -> Dict[str, Any]:
        """
        Find the local minimum value of a function in a given range.
        
        Args:
            expression: Function expression, e.g., "x**2 + 2*x"
            lower_bound: Lower bound of the search range
            upper_bound: Upper bound of the search range
        """
        from agent_c_tools.tools.math.safe_eval import create_safe_function
        _, optimize, _ = _import_scipy()
        
        try:
            f = create_safe_function(expression)
            result = optimize.minimize_scalar(f, bounds=(lower_bound, upper_bound), method='bounded')
            
            return {
                "x_value": float(result.x),
                "min_value": float(result.fun),
                "success": bool(result.success)
            }
        except Exception as e:
            return {"error": str(e)}
    
    @agentc_tool()
    async def find_root(
        self,
        expression: str,
        lower_bound: float,
        upper_bound: float
    ) -> str:
        """
        Find the root (zero) of a function in a given range.
        
        Args:
            expression: Function expression, e.g., "x**2 - 4"
            lower_bound: Lower bound of the search range
            upper_bound: Upper bound of the search range
        """
        from agent_c_tools.tools.math.safe_eval import create_safe_function
        _, optimize, _ = _import_scipy()
        
        try:
            f = create_safe_function(expression)
            result = optimize.brentq(f, lower_bound, upper_bound)
            return str(float(result))
        except Exception as e:
            return f"ERROR: {str(e)}"
    
    # ------ Matrix Calculation Tools ------
    
    @agentc_tool()
    async def matrix_operation(
        self,
        operation: Literal["multiply", "inverse", "determinant", "eigenvalues", "transpose", "add", "subtract"],
        matrix_a: List[List[float]],
        matrix_b: Optional[List[List[float]]] = None
    ) -> str:
        """
        Perform matrix operations.
        
        Args:
            operation: Operation type (multiply, inverse, determinant, eigenvalues, transpose, add, subtract)
            matrix_a: First matrix, format like [[1, 2], [3, 4]]
            matrix_b: Second matrix (required for multiply, add, subtract), same format as matrix_a
        """
        np = _import_numpy()
        
        try:
            # Convert to numpy arrays
            mat_a = np.array(matrix_a)
            
            if matrix_b is not None:
                mat_b = np.array(matrix_b)
        
            if operation == "determinant":
                result = np.linalg.det(mat_a)
                return str(result)
            elif operation == "inverse":
                result = np.linalg.inv(mat_a)
                return str(result.tolist())
            elif operation == "eigenvalues":
                result = np.linalg.eigvals(mat_a)
                return str(result.tolist())
            elif operation == "transpose":
                result = np.transpose(mat_a)
                return str(result.tolist())
            elif operation == "multiply" and matrix_b is not None:
                result = np.matmul(mat_a, mat_b)
                return str(result.tolist())
            elif operation == "add" and matrix_b is not None:
                result = mat_a + mat_b
                return str(result.tolist())
            elif operation == "subtract" and matrix_b is not None:
                result = mat_a - mat_b
                return str(result.tolist())
            else:
                return "ERROR: Unsupported operation or missing parameters"
        except Exception as e:
            return f"ERROR: {str(e)}"
    
    # ------ Visualization Tools ------
    
    @agentc_tool()
    async def plot_function(
        self,
        context: 'AbstractInteractionContext',
        expression: str,
        x_min: float = -10,
        x_max: float = 10,
        points: int = 1000
    ) -> str:
        """
        Plot a function graph and display it to the user.
        
        Args:
            expression: Function expression, e.g., "x**2 + 2*x"
            x_min: Minimum x-axis value (default: -10)
            x_max: Maximum x-axis value (default: 10)
            points: Number of sampling points (default: 1000)
        """
        from agent_c_tools.tools.math.safe_eval import create_safe_function
        np = _import_numpy()
        plt = _import_matplotlib()
        
        # Generate x values
        x_values = np.linspace(x_min, x_max, points)
        
        try:
            f = create_safe_function(expression)
            y_values = [f(x_val) for x_val in x_values]
            
            # Create image
            plt.figure(figsize=(10, 6))
            plt.plot(x_values, y_values)
            plt.grid(True)
            plt.title(f"y = {expression}")
            plt.axhline(y=0, color='k', linestyle='-', alpha=0.3)
            plt.axvline(x=0, color='k', linestyle='-', alpha=0.3)
            plt.xlabel('x')
            plt.ylabel('y')
            
            # Convert image to binary data
            buffer = io.BytesIO()
            plt.savefig(buffer, format='png')
            plt.close()
            buffer.seek(0)
            
            # Get binary data
            img_bytes = buffer.getvalue()
            
            # Create a name for the plot
            img_name = f"plot_{expression.replace(' ', '_')[:30]}.png"
            
            # Display the image using the context
            await context.render_media(
                content_type="image/png",
                name=img_name,
                content_bytes=img_bytes,
                sent_by_class=self.__class__.__name__,
                sent_by_function='plot_function'
            )
            
            return f"Plot created for y = {expression}"
        
        except Exception as e:
            plt.close()
            return f"ERROR: Error when plotting function: {str(e)}"
    
    @agentc_tool()
    async def plot_multiple_functions(
        self,
        context: 'AbstractInteractionContext',
        expressions: List[str],
        labels: Optional[List[str]] = None,
        x_min: float = -10,
        x_max: float = 10,
        points: int = 500
    ) -> str:
        """
        Plot graphs of multiple functions on the same plot.
        
        Args:
            expressions: List of function expressions, e.g., ["x**2", "2*x + 1"]
            labels: List of legend labels (optional, auto-generated if not provided)
            x_min: Minimum x-axis value (default: -10)
            x_max: Maximum x-axis value (default: 10)
            points: Number of sampling points (default: 500)
        """
        from agent_c_tools.tools.math.safe_eval import create_safe_function
        np = _import_numpy()
        plt = _import_matplotlib()
        
        try:
            if labels is None:
                labels = [f"f_{i+1}(x) = {expr}" for i, expr in enumerate(expressions)]
            
            if len(labels) != len(expressions):
                labels = [f"f_{i+1}(x) = {expr}" for i, expr in enumerate(expressions)]
            
            # Generate x values
            x_values = np.linspace(x_min, x_max, points)
            
            plt.figure(figsize=(10, 6))
            
            # Plot each function
            for i, expr in enumerate(expressions):
                try:
                    f = create_safe_function(expr)
                    y_values = [f(x_val) for x_val in x_values]
                    plt.plot(x_values, y_values, label=labels[i])
                except Exception as e:
                    return f"ERROR: Error when plotting function '{expr}': {str(e)}"
            
            plt.grid(True)
            plt.title("Function Comparison")
            plt.axhline(y=0, color='k', linestyle='-', alpha=0.3)
            plt.axvline(x=0, color='k', linestyle='-', alpha=0.3)
            plt.xlabel('x')
            plt.ylabel('y')
            plt.legend()
            
            # Convert image to binary data
            buffer = io.BytesIO()
            plt.savefig(buffer, format='png')
            plt.close()
            buffer.seek(0)
            
            # Get binary data
            img_bytes = buffer.getvalue()
            
            # Create a name for the plot
            img_name = f"multiplot_{len(expressions)}_functions.png"
            
            # Display the image using the context
            await context.render_media(
                content_type="image/png",
                name=img_name,
                content_bytes=img_bytes,
                sent_by_class=self.__class__.__name__,
                sent_by_function='plot_multiple_functions'
            )
            
            return f"Plot created comparing {len(expressions)} functions"
        except Exception as e:
            plt.close()
            return f"ERROR: {str(e)}"

    # ------ Statistics Analysis Tools ------

    @agentc_tool()
    async def statistics(
        self,
        data: List[float],
        operation: Literal["mean", "median", "std", "var", "min", "max", "sum", "count"]
    ) -> str:
        """
        Perform statistical analysis on a dataset.
        
        Args:
            data: List of data points, e.g., [1, 2, 3, 4, 5]
            operation: Statistical operation (mean, median, std, var, min, max, sum, count)
        """
        np = _import_numpy()
        
        try:
            values = np.array(data)
            
            if operation == "mean":
                result = float(np.mean(values))
            elif operation == "median":
                result = float(np.median(values))
            elif operation == "std":
                result = float(np.std(values))
            elif operation == "var":
                result = float(np.var(values))
            elif operation == "min":
                result = float(np.min(values))
            elif operation == "max":
                result = float(np.max(values))
            elif operation == "sum":
                result = float(np.sum(values))
            elif operation == "count":
                result = len(values)
            else:
                return "ERROR: Unsupported statistical operation"
            
            return str(result)
        except Exception as e:
            return f"ERROR: {str(e)}"

    @agentc_tool()
    async def summarize_data(self, data: List[float]) -> Dict[str, float]:
        """
        Generate a comprehensive statistical summary of a dataset.
        
        Args:
            data: List of data points, e.g., [1, 2, 3, 4, 5]
        """
        np = _import_numpy()
        
        try:
            values = np.array(data)
            
            return {
                "count": len(values),
                "mean": float(np.mean(values)),
                "median": float(np.median(values)),
                "std": float(np.std(values)),
                "min": float(np.min(values)),
                "max": float(np.max(values)),
                "q1": float(np.percentile(values, 25)),
                "q3": float(np.percentile(values, 75)),
            }
        except Exception as e:
            return {"error": str(e)}

    @agentc_tool()
    async def correlation(
        self,
        data_x: List[float],
        data_y: List[float]
    ) -> Dict[str, float]:
        """
        Calculate the Pearson correlation coefficient between two datasets.
        
        Args:
            data_x: First set of data, e.g., [1, 2, 3, 4, 5]
            data_y: Second set of data, e.g., [2, 3, 4, 5, 6]
        """
        np = _import_numpy()
        _, _, stats = _import_scipy()
        
        try:
            x = np.array(data_x)
            y = np.array(data_y)
            
            if len(x) != len(y):
                return {"error": "The two data sets must have the same length"}
            
            r, p = stats.pearsonr(x, y)
            
            return {
                "correlation": float(r),
                "p_value": float(p)
            }
        except Exception as e:
            return {"error": str(e)}
