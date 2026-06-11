# CSE 4802 – Software Maintenance Lab
## Lab 3: Transformation Tools
**Date:** June 12, 2026

---

## 1. Objective

The objective of this lab is to explore and demonstrate the use of transformation tools in Python software maintenance. Transformation tools convert programs between different forms of representations — typically from text (source code) to visual or structured output — helping maintainers understand, debug, and optimize systems that would be difficult to analyze through source code alone.

The tools explored in this lab are:
- **Loguru** – Enhanced Python logging library
- **PySnooper** – Line-by-line execution debugger
- **cProfile** – Built-in Python code profiler
- **VizTracer** – Visual execution tracer
- **SnakeViz** – Browser-based profiling visualizer

---

## 2. Introduction

A **transformation tool** converts programs between different forms of representations, usually between text and graphics. Because of the impact that visual representations can have on comprehension, use of a transformation tool can help the maintainer view and understand the system in a way that would not be possible with only source code.

In software maintenance, understanding what a program is doing at runtime — which functions are called, how long they take, what values variables hold, and where errors occur — is essential for debugging, refactoring, and optimization. The tools in this lab address these needs from different angles: some transform code execution into colored, structured logs; others produce visual flame graphs and charts that reveal performance bottlenecks at a glance.

---

## 3. Tools and Implementation

---

### 3.1 Loguru

#### 3.1.1 Overview

Loguru is a Python library that aims to bring enjoyable logging to Python programs. Unlike Python's built-in `logging` module which requires extensive configuration, Loguru provides a single `logger` object that works out of the box with minimal setup.

**Installation:**
```
pip install loguru
```

**Key Features:**
- One core `logger` object handles all logging configuration
- Built-in colored terminal output
- Easy file logging with custom formats
- Context-aware logging using `bind()` and `contextualize()`
- Exception catching with `@logger.catch()` decorator
- Fully descriptive exception tracebacks with variable values

---

#### 3.1.2 Task 1 – Basic Logging (All Log Levels)

Loguru provides seven logging levels. The `logger` object is imported directly and used without any additional setup.

**Code (task1_loguru_basic.py):**
```python
from loguru import logger

logger.debug("A debug message.")
logger.info("An info message.")
logger.success("A success message.")
logger.warning("A warning message.")
logger.error("An error message.")
logger.critical("A critical message.")
```

**Output:**

[Screenshot 1 – Loguru Basic Logging: All Log Levels in Terminal]

**Observation:** Each log level is displayed with a distinct color: DEBUG in blue, INFO in white, SUCCESS in green, WARNING in yellow, ERROR in red, and CRITICAL with a red background. Each entry automatically includes the timestamp, log level, module name, line number, and message — all without any extra configuration.

---

#### 3.1.3 Task 2 – File Logging with Custom Format

Loguru's `logger.add()` function is used to write log output to a file with a custom format string. The `serialize=True` option writes logs as JSON, which is useful for machine-readable log storage.

**Code (task2_loguru_file.py):**
```python
from loguru import logger

logger.add("app.log", format="{time:MMMM D, YYYY > HH:mm:ss!UTC} | {level} | {message}")

logger.info("Logging to file started.")
logger.warning("This is a warning saved to file.")
logger.error("This is an error saved to file.")

logger.add("app_serialized.log", format="{time:MMMM D, YYYY > HH:mm:ss!UTC} | {level} | {message}", serialize=True)
logger.info("This log entry is serialized as JSON.")
```

**Terminal Output:**

[Screenshot 2 – Loguru File Logging: Terminal Output]

**app.log File Contents (opened in VS Code):**

[Screenshot 3 – app.log File: Custom Formatted Log Entries]

**Observation:** The `logger.add()` function routes log output to a file alongside the terminal. The custom format `{time:MMMM D, YYYY > HH:mm:ss!UTC}` produces human-readable timestamps. The `diagnose=False` option can be used to hide sensitive variable values from exception tracebacks for security-sensitive applications.

---

#### 3.1.4 Task 3 – Contextualized Logging

Loguru allows attaching extra contextual information to log entries using the `@logger.contextualize()` decorator or the `logger.bind()` method. This is useful for tracing requests in web applications or microservices.

**Code (task3_loguru_context.py):**
```python
import sys
from loguru import logger

logger.add(sys.stderr, format="{time:MMMM D, YYYY > HH:mm:ss} | {level} | {message} | {extra}")

@logger.contextualize(seller_id="001", product_id="123")
def log():
    logger.info("A user requested a service.")

log()
```

**Output:**

[Screenshot 4 – Loguru Contextualize: Extra Fields in Log Output]

**Observation:** The `{extra}` placeholder in the format string captures all context variables bound to the logger. The output shows `{'seller_id': '001', 'product_id': '123'}` appended to the log entry. This technique is essential for distributed systems where requests need to be traced across multiple services.

---

#### 3.1.5 Task 4 – Exception Catching with @logger.catch

Loguru replaces the traditional `try/except` block with the `@logger.catch()` decorator. It automatically catches exceptions, logs them at the specified level with a custom message, and produces a fully descriptive traceback that includes the actual values of every variable involved.

**Code (task4_loguru_catch.py):**
```python
from loguru import logger

@logger.catch(level='CRITICAL', message="Not Good")
def func1(num1: int, num2: int):
    return num1 / num2

func1(2, 0)
```

**Output:**

[Screenshot 5 – Loguru @logger.catch: CRITICAL Exception with Full Traceback]

**Observation:** When `func1(2, 0)` is called, it raises a `ZeroDivisionError`. The `@logger.catch` decorator intercepts the exception and logs it at the CRITICAL level with the custom message "Not Good". The traceback shows the exact values (`num1 = 2`, `num2 = 0`) at the point of failure — far more informative than a standard Python traceback. This eliminates the need for boilerplate `try/except` blocks throughout the codebase.

---

### 3.2 PySnooper

#### 3.2.1 Overview

PySnooper is described as a "poor man's debugger." It is a Python package that prints the lines of code being executed along with the value of each variable by adding just one decorator — `@pysnooper.snoop()` — to any function. No IDE setup or breakpoints are needed.

**Installation:**
```
pip install pysnooper
```

**Key Features:**
- Traces every line executed inside a function
- Shows new variables, modified variables, and their values at each step
- Reports return values and elapsed time
- Can log to a file using `@pysnooper.snoop('/path/to/file.log')`
- Supports snooping a specific code block using `with pysnooper.snoop():`
- `normalize=True` removes machine-specific data for cleaner output
- `thread_info=True` includes multi-thread information

---

#### 3.2.2 Task 5 – Full Function Tracing with @pysnooper.snoop

The `@pysnooper.snoop()` decorator is placed above a function definition to trace its entire execution.

**Code (task5_pysnooper.py):**
```python
import pysnooper

@pysnooper.snoop()
def number_to_bits(number):
    if number:
        bits = []
        while number:
            number, remainder = divmod(number, 2)
            bits.insert(0, remainder)
        return bits
    else:
        return [0]

number_to_bits(6)
```

**Output:**

[Screenshot 6 – PySnooper: Line-by-Line Execution Trace of number_to_bits(6)]

**Observation:** PySnooper traces the complete execution of `number_to_bits(6)`. Starting with `number = 6`, it shows every line executed, every variable introduced (`bits = []`, `remainder = 0`), and every modification (`number = 3`, `bits = [0]`, `bits = [1, 0]`, etc.). The final return value `[1, 1, 0]` (the binary representation of 6) and elapsed time are also shown. This level of detail would normally require setting multiple breakpoints in a debugger.

---

#### 3.2.3 Task 6 – Partial Code Snooping with Context Manager

PySnooper can be applied to a specific block of code (rather than an entire function) using Python's `with` statement. This is useful when only a portion of a function is of interest.

**Code (task6_pysnooper_partial.py):**
```python
import pysnooper
import random

def foo():
    lst = []
    for i in range(10):
        lst.append(random.randrange(1, 1000))

    with pysnooper.snoop():
        lower = min(lst)
        upper = max(lst)
        mid = (lower + upper) / 2
        print(lower, mid, upper)

foo()
```

**Output:**

[Screenshot 7 – PySnooper: Partial Snooping with Context Manager]

**Observation:** Only the code inside the `with pysnooper.snoop():` block is traced. The loop that builds the list runs without tracing, and only the computation of `lower`, `upper`, and `mid` is reported. This selective approach avoids noisy output from parts of the code that do not need debugging.

---

### 3.3 Profiling Tools – cProfile

#### 3.3.1 Overview

Code profiling is a method used to detect how long each function or line of code takes to run and how often it gets executed. Python's built-in `cProfile` module provides deterministic profiling with low overhead and requires no code changes.

**Usage:**
```
python -m cProfile <script.py>
```

The profiling report shows:
- `ncalls` – Number of times the function was called
- `tottime` – Total time spent in the function (excluding sub-calls)
- `percall` – Time per individual call
- `cumtime` – Cumulative time including sub-calls
- `filename:lineno(function)` – Location of the function

---

#### 3.3.2 Task 7 – Profiling with cProfile

**Code (task7_cprofile.py):**
```python
def print_method(name):
    print(f"Hello, {name}!")

def test_print_method():
    names = ["Alice", "Bob", "Charlie"]
    for name in names:
        print_method(name)

test_print_method()
```

**Command:**
```
python -m cProfile task7_cprofile.py
```

**Output:**

[Screenshot 8 – cProfile: Function Call Profiling Table]

**Observation:** The profiler reports 10 function calls in 0.000 seconds (the program is very fast). The table shows that `print_method` was called 3 times and `test_print_method` once. cProfile is particularly valuable for larger programs where it can reveal which functions consume the most time, enabling targeted optimization without guesswork.

---

### 3.4 VizTracer

#### 3.4.1 Overview

VizTracer is a tool that helps understand Python code by tracing and visualizing its execution without making any changes to the source code. It generates an interactive HTML report showing a flame graph of all function calls over time.

**Installation:**
```
pip install viztracer
```

**Usage:**
```
viztracer -o result.html <script.py>
```

---

#### 3.4.2 Task 8 – Visualizing Factorial with VizTracer

**Code (task8_viztracer.py):**
```python
def factorial(x):
    if x == 1:
        return 1
    else:
        return (x * factorial(x - 1))

num = 7
result = factorial(num)
print("The factorial of", num, "is", result)
```

**Command:**
```
viztracer -o result.html task8_viztracer.py
```

**Terminal Output:**

[Screenshot 9 – VizTracer: Terminal Command and Trace Generation]

**Browser Visualization:**

[Screenshot 10 – VizTracer: Interactive Flame Graph in Browser]

**Observation:** VizTracer traces the entire execution and saves it to `result.html`. Opening the file in a browser reveals a flame graph where the x-axis represents time and the y-axis represents the call stack depth. The recursive `factorial` calls are clearly visible as a cascading stack of nested calls, each labeled with the function name and file location. This visual representation immediately communicates the recursive structure of the algorithm in a way that reading the source code alone cannot achieve.

---

### 3.5 SnakeViz

#### 3.5.1 Overview

SnakeViz is a browser-based visualization tool for Python's cProfile output. It reads `.profile` files generated by cProfile and renders them as interactive icicle charts or sunburst charts, making it easy to identify performance bottlenecks visually.

**Installation:**
```
pip install snakeviz --user
```

**Two-step process:**
1. Generate the `.profile` file:
   ```
   python -m cProfile -o result.profile <script.py>
   ```
2. Open the visualization:
   ```
   snakeviz result.profile
   ```

---

#### 3.5.2 Task 9 – Visualizing with SnakeViz

Using the same factorial script from Task 8, a `.profile` file was generated and visualized with SnakeViz.

**Commands:**
```
python -m cProfile -o result.profile task8_viztracer.py
snakeviz result.profile
```

**Browser Visualization:**

[Screenshot 11 – SnakeViz: Icicle Chart Profiling Visualization in Browser]

**Observation:** SnakeViz opens at `http://127.0.0.1:8081` and displays an icicle chart. Each row represents a function call layer, and the width of each block is proportional to the time spent in that function. The chart shows `builtins.exec` at the top (the outermost call), followed by the module execution, and then the individual function calls below. The sortable table at the bottom provides the same numeric data as the raw cProfile output but in a more navigable format. The Style dropdown allows switching between Icicle and Sunburst views.

---

## 4. Comparison of Tools

| Tool | Purpose | Requires Code Changes | Output Type | Best Used For |
|------|----------|----------------------|-------------|---------------|
| Loguru | Logging | Yes (add logger calls) | Colored terminal / File | Production logging, error tracking |
| PySnooper | Debugging | Yes (add decorator) | Terminal trace | Quickly understanding runtime behavior |
| cProfile | Profiling | No | Terminal table | Identifying slow functions |
| VizTracer | Visual tracing | No | Interactive HTML | Visualizing call flow over time |
| SnakeViz | Visual profiling | No | Browser chart | Identifying bottlenecks visually |

---

## 5. Conclusion

This lab demonstrated five transformation tools that convert Python program execution into different forms of representation — from structured colored logs to interactive browser-based visualizations.

**Loguru** proved to be a powerful drop-in replacement for Python's built-in logging module, offering colorized output, file logging, context binding, and automatic exception catching with minimal code. **PySnooper** enabled zero-configuration line-by-line debugging by simply adding a single decorator, revealing variable values at every execution step without needing a debugger or IDE.

**cProfile** provided a quantitative view of program performance through a function call table, while **VizTracer** transformed the same execution data into a visual flame graph that makes the call hierarchy and timing immediately apparent. **SnakeViz** extended cProfile's output into a browser-based interactive icicle chart, making it significantly easier to navigate profiling results for larger programs.

The key insight from this lab is that each tool addresses a different dimension of program understanding: logging captures what happened, debugging shows how it happened step by step, and profiling reveals where time was spent. Using these tools together gives a maintainer a complete picture of a program's behavior that is impossible to obtain from source code alone — which is the fundamental purpose of transformation tools in software maintenance.

---

*End of Lab Report*
