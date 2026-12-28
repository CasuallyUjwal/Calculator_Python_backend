import re
from pathlib import Path
import subprocess
import sys

from flask import Flask, render_template, request

app = Flask(__name__)

BASE_DIR = Path(__file__).resolve().parent
CALCULATOR_FILE = BASE_DIR / "calculator.py"


@app.route("/", methods=["GET", "POST"])
def home():
    result = None
    expression = ""

    if request.method == "POST":
        expression = request.form.get("expression", "").strip()
        expression = re.sub(
    r"(?<=[0-9])\s*([+\-x÷])\s*(?=[0-9])",
    r" \1 ",
    expression
)

        if expression:
            try:
                completed = subprocess.run(
                    [sys.executable, str(CALCULATOR_FILE)],
                    input=expression + "\n",
                    capture_output=True,
                    text=True,
                    cwd=BASE_DIR,
                    timeout=3
                )

                if completed.returncode == 0:
                    result = completed.stdout.strip() or "Your expression did not produce a result."
                else:
                    result = "There was an error processing that expression. Check the format and try again."

            except subprocess.TimeoutExpired:
                result = "The calculation took too long. Please try a simpler expression."
            except Exception:
                result = "Something went wrong while running the calculator."

        else:
            result = "Please enter an expression."

    return render_template("index.html", result=result, expression=expression)


if __name__ == "__main__":
    app.run(debug=True)
