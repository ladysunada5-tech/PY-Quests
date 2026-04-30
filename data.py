# data.py
QUESTIONS = [
    # Core CS (10 Questions)
    {"q": "What is the time complexity of searching a value in a balanced Binary Search Tree?", "options": ["O(1)", "O(n)", "O(log n)", "O(n^2)"], "a": 2},
    {"q": "Which data structure follows the Last-In-First-Out (LIFO) principle?", "options": ["Queue", "Stack", "Linked List", "Heap"], "a": 1},
    {"q": "What is a 'deadlock' in Operating Systems?", "options": ["A fast-running process", "A process that finished early", "Processes waiting indefinitely for each other", "A memory leak"], "a": 2},
    {"q": "Which sorting algorithm has the best average-case performance?", "options": ["Bubble Sort", "Quick Sort", "Selection Sort", "Insertion Sort"], "a": 1},
    {"q": "What does 'Atomicity' refer to in ACID properties of databases?", "options": ["All or nothing execution", "Data consistency", "Concurrent access", "Durability"], "a": 0},
    {"q": "In networking, which layer is responsible for IP addressing?", "options": ["Physical", "Data Link", "Network", "Transport"], "a": 2},
    {"q": "A 'Hash Map' uses which function to map keys to indices?", "options": ["Recursive function", "Hash function", "Linear function", "Boolean function"], "a": 1},
    {"q": "What is the primary purpose of Virtual Memory?", "options": ["Speed up CPU", "Increase disk space", "Allow execution of processes larger than RAM", "Encrypt data"], "a": 2},
    {"q": "Which algorithm is used to find the shortest path in a weighted graph?", "options": ["Dijkstra's", "Binary Search", "Depth First Search", "Kruskal's"], "a": 0},
    {"q": "In OOP, what is 'Encapsulation'?", "options": ["Inheriting classes", "Hiding internal state and requiring interface", "Overloading methods", "Defining multiple constructors"], "a": 1},
    
    # Python Specific (5 Questions)
    {"q": "What is a Python 'Decorator'?", "options": ["A tool for UI design", "A function that modifies the behavior of another function", "A class attribute", "A specific naming convention"], "a": 1},
    {"q": "Which PEP document provides the style guide for Python code?", "options": ["PEP 20", "PEP 484", "PEP 8", "PEP 0"], "a": 2},
    {"q": "What is the result of [x**2 for x in range(3)]?", "options": ["[1, 4, 9]", "[0, 1, 4]", "[0, 1, 2]", "[1, 2, 3]"], "a": 1},
    {"q": "Which keyword is used to handle exceptions in Python?", "options": ["catch", "handle", "try", "error"], "a": 2},
    {"q": "What does the 'self' parameter in a Python class method represent?", "options": ["The class itself", "A reserved keyword for global variables", "The instance of the object", "Nothing, it is optional"], "a": 2}
]