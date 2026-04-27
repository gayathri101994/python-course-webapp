from flask import Flask, render_template, request

app = Flask(__name__)

# =========================
# MODULE 1 CONTENT (TEACHER STYLE)
# =========================

content = {

"basics": {
"title": "module 1: Python Fundamentals",
"sections": [

{"heading":"What is Python?",
"text":"Python is a high-level, interpreted programming language known for simplicity and readability. It is widely used in web development, data science, AI, and automation.",
"code":"x = 5\ny = 10\nprint(x + y)",
"output":"15"},

{"heading":"print() Function",
"text":"The print() function is used to display output on the screen.",
"code":"print('Hello World')\nprint('A','B','C')",
"output":"Hello World\nA B C"},

{"heading":"Escape Sequences",
"text":"Escape sequences are special characters used in strings like \\n for newline and \\t for tab.",
"code":"print('Line1\\nLine2')",
"output":"Line1\nLine2"},

{"heading":"Data Types",
"text":"Python automatically assigns data types such as int, float, string and boolean.",
"code":"x=10\ny=2.5\nname='Sam'\nflag=True\nprint(type(x))\nprint(type(name))",
"output":"<class 'int'>\n<class 'str'>"},

{"heading":"Operators",
"text":"Operators perform arithmetic and logical operations.",
"code":"print(10//3)\nprint(10%3)\nprint(2**3)",
"output":"3\n1\n8"},

{"heading":"Lists",
"text":"Lists are mutable collections of elements.",
"code":"lst=[1,2,3]\nlst.append(4)\nprint(lst)",
"output":"[1,2,3,4]"},
{
"heading": "List Operations",
"text": "Lists support multiple operations such as adding, removing, indexing and slicing. Since lists are mutable, we can modify them anytime.",
"code": "lst = [1,2,3]\nlst.append(4)\nlst.insert(1,10)\nprint(lst)\nlst.remove(2)\nprint(lst)\nlst.pop()\nprint(lst)",
"output": "[1,10,2,3,4]\n[1,10,3,4]\n[1,10,3]"
},
{"heading":"Tuples",
"text":"Tuples are immutable collections.",
"code":"t=(10,20,30)\nprint(t[1])",
"output":"20"},
{
"heading": "Tuple Operations",
"text": "Tuples are immutable, so we cannot modify them. But we can access elements, count occurrences and find index.",
"code": "t = (10,20,30,20)\nprint(t.count(20))\nprint(t.index(30))",
"output": "2\n2"
},
{"heading":"Dictionary",
"text":"Dictionary stores data as key-value pairs.",
"code":"d={'name':'Ram','age':20}\nprint(d['name'])",
"output":"Ram"},
{
"heading": "Dictionary Operations",
"text": "Dictionary allows insertion, update and deletion of key-value pairs.",
"code": "d = {'a':1,'b':2}\nd['c'] = 3\nprint(d)\nd.pop('b')\nprint(d)\nprint(d.keys())",
"output": "{'a':1,'b':2,'c':3}\n{'a':1,'c':3}\ndict_keys(['a','c'])"
},
{"heading":"Set",
"text":"Sets store unique values.",
"code":"s={1,2,2,3}\nprint(s)",
"output":"{1,2,3}"},
{
"heading": "Set Operations",
"text": "Sets support mathematical operations like union, intersection and difference.",
"code": "a = {1,2,3}\nb = {2,3,4}\nprint(a | b)\nprint(a & b)\nprint(a - b)",
"output": "{1,2,3,4}\n{2,3}\n{1}"
},
{"heading":"Conditional Statements",
"text":"Used for decision making.",
"code":"x=5\nif x>3:\n print('Yes')",
"output":"Yes"},

{"heading":"Loops",
"text":"Loops repeat tasks.",
"code":"for i in range(3):\n print(i)",
"output":"0\n1\n2"}
]
}
,
"functions": {
"title": "Module 2: functions ",
"sections": [
{
"heading":"Functions - Complete Explanation",
"text":"A function is a reusable block of code that performs a specific task. In Python, functions are first-class objects, meaning they can be assigned to variables, passed as arguments, and returned from other functions. Functions improve modularity, readability, and reduce redundancy.",
"code":"def add(a, b):\n    return a + b\n\nresult = add(2,3)\nprint(result)",
"output":"5"
},

{
"heading":"Function Working (Execution Model)",
"text":"When a function is defined, Python creates a function object in memory. When called, a stack frame is created, arguments are passed, execution happens in local scope, and the result is returned.",
"code":"def greet(name):\n    print('Hello', name)\n\ngreet('Alice')",
"output":"Hello Alice"
},

{
"heading":"Types of Functions",
"text":"Python supports different types of functions such as built-in functions, user-defined functions, lambda functions, and recursive functions.",
"code":"# Built-in\nprint(len([1,2,3]))\n\n# User-defined\ndef square(x):\n    return x*x\n\n# Lambda\ncube = lambda x: x**3\n\nprint(square(4), cube(2))",
"output":"16 8"
},

{
"heading":"Function Arguments (Detailed)",
"text":"Functions can accept different types of arguments: positional, keyword, default, *args (multiple values), and **kwargs (key-value pairs).",
"code":"def demo(a, b=10, *args, **kwargs):\n    print(a, b, args, kwargs)\n\ndemo(1,2,3,4,x=5,y=6)",
"output":"1 2 (3, 4) {'x': 5, 'y': 6}"
},

{
"heading":"Return vs Print",
"text":"The return statement sends a value back to the caller, while print only displays output and does not store it.",
"code":"def add(a,b):\n    return a+b\n\nx = add(2,3)\nprint(x)",
"output":"5"
},

{
"heading":"Recursion",
"text":"Recursion is when a function calls itself. It must include a base case to prevent infinite recursion.",
"code":"def fact(n):\n    if n==1:\n        return 1\n    return n*fact(n-1)\n\nprint(fact(5))",
"output":"120"
},

{
"heading":"Scope (LEGB Rule)",
"text":"Python follows LEGB rule: Local, Enclosing, Global, Built-in. Variables are searched in this order.",
"code":"x=10\n\ndef func():\n    x=5\n    print(x)\n\nfunc()\nprint(x)",
"output":"5\n10"
},

{
"heading":"Data Types - Deep Explanation",
"text":"Data types define how data is stored and what operations can be performed. Python is dynamically typed and strongly typed.",
"code":"x=10\ny=3.14\nname='Sam'\nflag=True\nprint(type(x), type(name))",
"output":"<class 'int'> <class 'str'>"
},

{
"heading":"Mutable vs Immutable",
"text":"Mutable objects can be changed after creation (list, dict, set). Immutable objects cannot be changed (int, tuple, string).",
"code":"lst=[1,2]\nlst.append(3)\nprint(lst)",
"output":"[1,2,3]"
},

{
"heading":"Memory Reference Concept",
"text":"Variables store references to objects in memory. Multiple variables can refer to the same object.",
"code":"a=[1,2]\nb=a\nb.append(3)\nprint(a)",
"output":"[1,2,3]"
},

{
"heading":"List, Tuple, Set, Dictionary",
"text":"List is ordered and mutable, tuple is ordered and immutable, set stores unique values, dictionary stores key-value pairs.",
"code":"lst=[1,2]\nt=(1,2)\ns={1,2,2}\nd={'a':1}\nprint(lst,t,s,d)",
"output":"[1,2] (1,2) {1,2} {'a':1}"
},

{
"heading":"Beautiful Soup - Complete Explanation",
"text":"Beautiful Soup is a Python library used to parse HTML and XML documents. It converts raw HTML into a tree structure, allowing easy navigation, searching, and data extraction.",
"code":"from bs4 import BeautifulSoup\nhtml = '<h1>Hello</h1>'\nsoup = BeautifulSoup(html,'html.parser')\nprint(soup.h1.text)",
"output":"Hello"
},

{
"heading":"Web Scraping Workflow",
"text":"Web scraping involves fetching a webpage, parsing HTML, and extracting required data.",
"code":"import requests\nfrom bs4 import BeautifulSoup\n\nres = requests.get('https://example.com')\nsoup = BeautifulSoup(res.text,'html.parser')\nprint(soup.title.text)",
"output":"Example Domain"
},

{
"heading":"Finding and Extracting Data",
"text":"Beautiful Soup provides methods like find(), find_all(), and select() to locate elements in HTML.",
"code":"soup.find('h1')\nsoup.find_all('p')\nsoup.select('div')",
"output":"HTML elements"
},

{
"heading":"Extracting Attributes",
"text":"HTML attributes such as links can be extracted using get().",
"code":"for link in soup.find_all('a'):\n    print(link.get('href'))",
"output":"URLs"
}
]   # ← CLOSE sections list

},  # ← CLOSE functions module
"numpy and matplotlib": {
"title": "Module 3: NumPy and Matplotlib",
"sections": [

{
"heading": "Creating Arrays",
"text": "NumPy is used for numerical computations.",
"code": "import numpy as np\na = np.array([1,2,3])\nprint(a)",
"output": "[1 2 3]"
},

{
"heading": "1D Slicing",
"text": "Basic slicing in NumPy.",
"code": "arr = np.array([10,20,30,40,50])\nprint(arr[1:4])\nprint(arr[::-1])",
"output": "[20 30 40]\n[50 40 30 20 10]"
},

{
"heading": "2D Slicing",
"text": "Access rows and columns.",
"code": "arr = np.array([[1,2,3],[4,5,6],[7,8,9]])\nprint(arr[:,0])",
"output": "[1 4 7]"
},
{
"heading": "Reshaping Arrays",
"text": "NumPy allows changing the shape of arrays without changing data.",
"code": "import numpy as np\narr = np.arange(6)\nreshaped = arr.reshape(2,3)\nprint(reshaped)",
"output": "[[0 1 2]\n [3 4 5]]"
},
{
"heading": "Array Concatenation",
"text": "Arrays can be combined using concatenate().",
"code": "import numpy as np\na = np.array([1,2])\nb = np.array([3,4])\nprint(np.concatenate((a,b)))",
"output": "[1 2 3 4]"
},
{
"heading": "Boolean Indexing",
"text": "Filter elements using conditions.",
"code": "import numpy as np\narr = np.array([10,20,30,40])\nprint(arr[arr > 20])",
"output": "[30 40]"
},
{
"heading": "Random Numbers",
"text": "Generate random values using NumPy.",
"code": "import numpy as np\nprint(np.random.rand(3))",
"output": "[random values]"
},
{
"heading": "Matrix Multiplication",
"text": "Dot product is used for matrix multiplication.",
"code": "import numpy as np\na = np.array([[1,2],[3,4]])\nb = np.array([[5,6],[7,8]])\nprint(np.dot(a,b))",
"output": "[[19 22]\n [43 50]]"
},
{
"heading": "Flattening Array",
"text": "Convert multi-dimensional array into 1D.",
"code": "import numpy as np\narr = np.array([[1,2],[3,4]])\nprint(arr.flatten())",
"output": "[1 2 3 4]"
},
{
"heading": "Statistical Functions",
"text": "NumPy provides statistical functions.",
"code": "import numpy as np\narr = np.array([1,2,3,4])\nprint(np.std(arr))",
"output": "1.118..."
},
{
"heading": "Mean, Median and Standard Deviation",
"text": "Mean is the average, median is the middle value, and standard deviation measures spread.",
"code": "import numpy as np\narr = np.array([1,2,3,4,5])\nprint(np.mean(arr))\nprint(np.median(arr))\nprint(np.std(arr))",
"output": "3.0\n3.0\n1.41421356"
},
{
"heading": "Variance",
"text": "Variance measures how far values are spread from the mean.",
"code": "import numpy as np\narr = np.array([1,2,3,4,5])\nprint(np.var(arr))",
"output": "2.0"
},
{
"heading": "Minimum, Maximum and Range",
"text": "Find smallest, largest and difference between them.",
"code": "import numpy as np\narr = np.array([10,20,30,40])\nprint(np.min(arr))\nprint(np.max(arr))\nprint(np.max(arr)-np.min(arr))",
"output": "10\n40\n30"
},
{
"heading": "Percentiles",
"text": "Percentiles show relative position of data (25%, 50%, 75%).",
"code": "import numpy as np\narr = np.array([1,2,3,4,5])\nprint(np.percentile(arr,25))\nprint(np.percentile(arr,50))\nprint(np.percentile(arr,75))",
"output": "2.0\n3.0\n4.0"
},
{
"heading": "Histogram",
"text": "Shows distribution.",
"code": "import matplotlib.pyplot as plt\ndata=[1,2,2,3]\nplt.hist(data)\nplt.show()",
"output": "Histogram displayed"
},

{
"heading": "Bar Chart",
"text": "Compare values.",
"code": "plt.bar(['A','B'],[10,20])\nplt.show()",
"output": "Bar chart displayed"
},

{
"heading": "Pie Chart",
"text": "Shows percentage.",
"code": "plt.pie([40,60],labels=['A','B'],autopct='%1.1f%%')\nplt.show()",
"output": "Pie chart displayed"
}
]   # ← CLOSE sections list

},
"pandas and differential equation": {
"title": "Module 4: Pandas and Differential Equations",
"sections": [

# ===== PANDAS SERIES =====
{
"heading": "Pandas Series",
"text": "Series is a 1D labeled array.",
"code": "import pandas as pd\ns = pd.Series([10,20,30])\nprint(s)",
"output": "0 10\n1 20\n2 30"
},
{
"heading": "Series Indexing",
"text": "Access elements using index labels or position.",
"code": "import pandas as pd\ns = pd.Series([10,20,30], index=['a','b','c'])\nprint(s['b'])",
"output": "20"
},
{
"heading": "Series Operations",
"text": "Perform vector operations.",
"code": "print(s*2)",
"output": "0 20\n1 40\n2 60"
},

# ===== DATAFRAME =====
{
"heading": "Creating DataFrame",
"text": "DataFrame is a 2D structure.",
"code": "import pandas as pd\ndata = {'A':[1,2],'B':[3,4]}\ndf = pd.DataFrame(data)\nprint(df)",
"output": "   A  B\n0  1  3\n1  2  4"
},
{
"heading": "Handling Missing Values",
"text": "Use isnull() and fillna() to handle missing data.",
"code": "import pandas as pd\ns = pd.Series([1,None,3])\nprint(s.isnull())\nprint(s.fillna(0))",
"output": "0 False\n1 True\n2 False\n\n0 1\n1 0\n2 3"
},
{
"heading": "Filtering Data",
"text": "Filter rows using condition.",
"code": "print(df[df['A']>1])",
"output": "   A  B\n1  2  4"
},
{
"heading": "Adding New Column",
"text": "You can create new columns easily.",
"code": "import pandas as pd\ndf = pd.DataFrame({'A':[1,2],'B':[3,4]})\ndf['C'] = df['A'] + df['B']\nprint(df)",
"output": "   A  B  C\n0  1  3  4\n1  2  4  6"
},
{
"heading": "Sorting Data",
"text": "Sort values using sort_values().",
"code": "import pandas as pd\ndf = pd.DataFrame({'A':[3,1,2]})\nprint(df.sort_values('A'))",
"output": "   A\n1  1\n2  2\n0  3"
},
{
"heading": "GroupBy Operation",
"text": "Group data and perform aggregation.",
"code": "import pandas as pd\ndf = pd.DataFrame({'Dept':['A','A','B'],'Marks':[50,60,70]})\nprint(df.groupby('Dept').mean())",
"output": "      Marks\nDept      \nA        55\nB        70"
},
{
"heading": "Reading CSV File",
"text": "Load external datasets using read_csv().",
"code": "import pandas as pd\n# df = pd.read_csv('data.csv')\nprint('CSV loaded')",
"output": "CSV loaded"
},
# ===== DIFFERENTIAL EQUATIONS =====
{
"heading": "What is Differential Equation?",
"text": "A differential equation relates a function with its derivatives. Used in physics, engineering and data science.",
"code": "print('dy/dx = -2y')",
"output": "dy/dx = -2y"
},
{
"heading": "Initial Value Problem",
"text": "Solve ODE with initial condition.",
"code": "from scipy.integrate import odeint\nimport numpy as np\n\ndef model(y,t): return -2*y\n\nt = np.linspace(0,5)\ny = odeint(model,1,t)\nprint(y[0])",
"output": "[1.]"
},
{
"heading": "Solving Differential Equation",
"text": "Using scipy to solve ODE.",
"code": "from scipy.integrate import odeint\nimport numpy as np\n\ndef model(y,t):\n    return -2*y\n\nt = np.linspace(0,5)\ny = odeint(model,1,t)\nprint(y[:3])",
"output": "[approx values]"
},

{
"heading": "Plotting Solution",
"text": "Visualize solution.",
"code": "import matplotlib.pyplot as plt\nplt.plot(t,y)\nplt.show()",
"output": "Graph displayed"
}
]
},
"module5": {
    "title": "Random Library & Simple Games",
    "sections": [

        {
            "heading": "Random Numbers",
            "text": "The random module is used to generate random numbers.",
            "code": "import random\nprint(random.randint(1,10))",
            "output": "Example: 7"
        },

        {
            "heading": "Random Choice",
            "text": "Select a random item from a list.",
            "code": "import random\nitems = ['apple','banana','cherry']\nprint(random.choice(items))",
            "output": "Example: banana"
        },

        {
            "heading": "Guessing Game",
            "text": "Simple number guessing game.",
            "code": "import random\nnum = random.randint(1,5)\nguess = int(input('Enter number: '))\nif guess == num:\n    print('Correct')\nelse:\n    print('Wrong')",
            "output": "User dependent"
        },

        {
            "heading": "Dice Game",
            "text": "Simulate rolling a dice.",
            "code": "import random\nprint(random.randint(1,6))",
            "output": "Example: 4"
        },
          {
            "heading": "Random Integer",
            "text": "Generate a random integer between two values using randint().",
            "code": "import random\nnum = random.randint(1, 10)\nprint(num)",
            "output": "Example: 7"
        },

        {
            "heading": "Random Float",
            "text": "Generate a random float between 0 and 1.",
            "code": "import random\nnum = random.random()\nprint(num)",
            "output": "Example: 0.56"
        },

        {
            "heading": "Random Choice",
            "text": "Pick a random item from a list.",
            "code": "import random\nfruits = ['apple','banana','cherry']\nprint(random.choice(fruits))",
            "output": "Example: banana"
        },

        {
            "heading": "Shuffle List",
            "text": "Shuffle elements in a list randomly.",
            "code": "import random\nnumbers = [1,2,3,4]\nrandom.shuffle(numbers)\nprint(numbers)",
            "output": "Example: [3,1,4,2]"
        },

        {
            "heading": "Random Sample",
            "text": "Pick unique random elements from a range.",
            "code": "import random\nnums = random.sample(range(1,10),3)\nprint(nums)",
            "output": "Example: [2,5,8]"
        },

        {
            "heading": "Dice Simulation",
            "text": "Simulate rolling a dice.",
            "code": "import random\ndice = random.randint(1,6)\nprint('Dice:', dice)",
            "output": "Example: Dice: 4"
        },

        {
            "heading": "Coin Toss",
            "text": "Simulate a coin toss using random choice.",
            "code": "import random\nprint(random.choice(['Heads','Tails']))",
            "output": "Example: Heads"
        },

        {
            "heading": "Number Guessing Game",
            "text": "Compare guessed number with random number.",
            "code": "import random\nnum = random.randint(1,5)\nguess = 3\nif guess == num:\n    print('Correct')\nelse:\n    print('Wrong, number was', num)",
            "output": "Example: Wrong, number was 2"
        },

        {
            "heading": "Rock Paper Scissors",
            "text": "Computer randomly selects a move.",
            "code": "import random\nchoices = ['rock','paper','scissors']\nprint('Computer:', random.choice(choices))",
            "output": "Example: Computer: rock"
        },

        {
            "heading": "Password Generator",
            "text": "Generate a simple random password.",
            "code": "import random\nchars = 'abc123'\npassword = ''\nfor i in range(5):\n    password += random.choice(chars)\nprint(password)",
            "output": "Example: a1b2c"
        }

    ]
}
}
# =========================
# MCQs (ENGINEERING LEVEL)
# =========================

questions_data = {

"basics": {

# -------- EASY (10) --------
"easy":[
{"q":"print(2+3)","opts":["5","6","Error","None"],"ans":"5"},
{"q":"type(10)","opts":["int","str","float","bool"],"ans":"int"},
{"q":"print('Hello\\nWorld')","opts":["One line","Two lines","Error","None"],"ans":"Two lines"},
{"q":"lst=[1,2,3]; print(lst[1])","opts":["1","2","3","Error"],"ans":"2"},
{"q":"print(5//2)","opts":["2","2.5","3","Error"],"ans":"2"},
{"q":"t=(1,2,3); print(t[0])","opts":["0","1","2","Error"],"ans":"1"},
{"q":"d={'a':1}; print(d['a'])","opts":["a","1","Error","None"],"ans":"1"},
{"q":"len({1,2,2,3})","opts":["4","3","2","Error"],"ans":"3"},
{"q":"for i in range(3): print(i)","opts":["1 2 3","0 1 2","Error","None"],"ans":"0 1 2"},
{"q":"print(True and False)","opts":["True","False","Error","None"],"ans":"False"}
],

# -------- MEDIUM (5) --------
"medium":[
{"q":"x=5\nif x>2: print('A') else: print('B')","opts":["A","B","Error","None"],"ans":"A"},
{"q":"lst=[1,2]; lst.append(3); len(lst)","opts":["2","3","4","Error"],"ans":"3"},
{"q":"print(2**3)","opts":["6","8","9","Error"],"ans":"8"},
{"q":"print('5'*2)","opts":["10","55","Error","None"],"ans":"55"},
{"q":"print(bool(0))","opts":["True","False","Error","None"],"ans":"False"}
],

# -------- HARD (3) --------
"hard":[
{"q":"print(10/3)","opts":["3","3.3","3.333...","Error"],"ans":"3.333..."},
{"q":"x=[1,2]; y=x; y.append(3); print(x)","opts":["[1,2]","[1,2,3]","Error","None"],"ans":"[1,2,3]"},
{"q":"print(3>2>1)","opts":["True","False","Error","None"],"ans":"True"}
]
},
"functions":{

# ================= EASY =================
"easy":[

{"q":"What is the output?\ndef f():\n    print('Hi')\nf()",
"opts":["Hi","Error","None","f"],
"ans":"Hi"},

{"q":"What is returned?\ndef f():\n    return 5\nprint(f())",
"opts":["5","None","Error","f"],
"ans":"5"},

{"q":"Identify the output:\ndef add(a,b):\n    print(a+b)\nadd(2,3)",
"opts":["5","23","Error","None"],
"ans":"5"},

{"q":"Which type of function is this?\nsquare = lambda x: x*x",
"opts":["Recursive","Lambda","Generator","Normal"],
"ans":"Lambda"},

{"q":"What is printed?\ndef f(a,b=2):\n    print(a+b)\nf(3)",
"opts":["5","6","Error","None"],
"ans":"5"},

{"q":"What is output?\ndef f():\n    pass\nprint(f())",
"opts":["None","0","Error","pass"],
"ans":"None"},

{"q":"What is printed?\ndef f(a,b):\n    print(a,b)\nf(b=2,a=1)",
"opts":["1 2","2 1","Error","None"],
"ans":"1 2"},

{"q":"Output?\ndef f(*a):\n    print(len(a))\nf(1,2,3)",
"opts":["3","1","0","Error"],
"ans":"3"},

{"q":"What is printed?\nx=10\ndef f():\n    print(x)\nf()",
"opts":["10","Error","None","0"],
"ans":"10"},

{"q":"What is output?\ndef f():\n    return\nprint(f())",
"opts":["None","Error","0","return"],
"ans":"None"}

],

# ================= MEDIUM =================
"medium":[

{"q":"Output?\ndef f(a,b):\n    return a*b\nprint(f(2,3))",
"opts":["5","6","Error","None"],
"ans":"6"},

{"q":"Output?\ndef f(x):\n    return x+1\nprint(f(f(2)))",
"opts":["3","4","5","Error"],
"ans":"4"},

{"q":"Output?\ndef f(a=[]):\n    a.append(1)\n    return a\nprint(f()); print(f())",
"opts":["[1] [1]","[1] [1,1]","Error","None"],
"ans":"[1] [1,1]"},

{"q":"Output?\ndef f(x,y=5):\n    return x+y\nprint(f(3))",
"opts":["8","5","3","Error"],
"ans":"8"},

{"q":"Output?\ndef f(a,b):\n    return a+b\nprint(f(b=2,a=3))",
"opts":["5","23","Error","None"],
"ans":"5"},

{"q":"Output?\ndef f(x):\n    if x==0:\n        return 0\n    return x + f(x-1)\nprint(f(3))",
"opts":["6","3","0","Error"],
"ans":"6"},

{"q":"Output?\ndef f():\n    print('A')\n    return\n    print('B')\nf()",
"opts":["A","A B","B","None"],
"ans":"A"},

{"q":"Output?\ndef f(x):\n    return lambda y: x+y\na = f(2)\nprint(a(3))",
"opts":["5","6","Error","None"],
"ans":"5"},

{"q":"Output?\ndef f(x=[]):\n    x.append(1)\n    print(x)\nf(); f()",
"opts":["[1] [1]","[1] [1,1]","Error","None"],
"ans":"[1] [1,1]"},

{"q":"Output?\ndef f(a,b=10,c=20):\n    return a+b+c\nprint(f(1,2))",
"opts":["23","13","3","Error"],
"ans":"23"},

],

# ================= HARD =================
"hard":[

{"q":"Output?\ndef f(x):\n    if x==0:\n        return 1\n    return x*f(x-1)\nprint(f(4))",
"opts":["24","16","10","Error"],
"ans":"24"},

{"q":"Output?\ndef f(x, lst=[]):\n    lst.append(x)\n    return lst\nprint(f(1)); print(f(2))",
"opts":["[1] [2]","[1] [1,2]","Error","None"],
"ans":"[1] [1,2]"},

{"q":"Output?\ndef f(x):\n    return x*x\nprint(list(map(f,[1,2,3])))",
"opts":["[1,4,9]","[1,2,3]","Error","None"],
"ans":"[1,4,9]"},

{"q":"Output?\ndef f(x):\n    return x%2==0\nprint(list(filter(f,[1,2,3,4])))",
"opts":["[2,4]","[1,3]","Error","None"],
"ans":"[2,4]"},

{"q":"Output?\ndef outer(x):\n    def inner(y):\n        return x+y\n    return inner\nf = outer(5)\nprint(f(3))",
"opts":["8","5","3","Error"],
"ans":"8"},

{"q":"Output?\ndef f(x):\n    return x if x<2 else f(x-1)+f(x-2)\nprint(f(5))",
"opts":["5","8","13","Error"],
"ans":"5"},

{"q":"Output?\ndef f(x):\n    return lambda y: lambda z: x+y+z\nprint(f(1)(2)(3))",
"opts":["6","5","Error","None"],
"ans":"6"},

{"q":"Output?\ndef f(x, y):\n    x += [y]\n    return x\nl=[1,2]\nprint(f(l,3)); print(l)",
"opts":["[1,2,3] [1,2,3]","[1,2,3] [1,2]","Error","None"],
"ans":"[1,2,3] [1,2,3]"},

{"q":"Output?\ndef f(x):\n    return x + f(x-1) if x>0 else 0\nprint(f(4))",
"opts":["10","4","0","Error"],
"ans":"10"},

{"q":"Output?\ndef f(a,b,c=5):\n    return a+b+c\nprint(f(1,c=2,b=3))",
"opts":["6","10","Error","None"],
"ans":"6"}

]
},
"numpy and matplotlib":{

# ================= EASY =================
"easy":[

{"q":"What is the output?\nimport numpy as np\narr = np.array([1,2,3])\nprint(arr[1])",
"opts":["1","2","3","Error"],
"ans":"2"},

{"q":"Output?\nimport numpy as np\narr = np.array([10,20,30])\nprint(arr[:2])",
"opts":["[10 20]","[20 30]","[10]","Error"],
"ans":"[10 20]"},

{"q":"Output?\nimport numpy as np\narr = np.arange(3)\nprint(arr)",
"opts":["[0 1 2]","[1 2 3]","[0 1 2 3]","Error"],
"ans":"[0 1 2]"},

{"q":"Output?\nimport numpy as np\narr = np.array([1,2,3])\nprint(arr*2)",
"opts":["[2 4 6]","[1 2 3 1 2 3]","Error","None"],
"ans":"[2 4 6]"},

{"q":"Output?\nimport numpy as np\narr = np.array([5,10,15])\nprint(np.sum(arr))",
"opts":["30","15","10","Error"],
"ans":"30"},

{"q":"Output?\nimport numpy as np\narr = np.array([1,2,3])\nprint(arr[::-1])",
"opts":["[3 2 1]","[1 2 3]","Error","None"],
"ans":"[3 2 1]"},

{"q":"Output?\nimport matplotlib.pyplot as plt\nplt.plot([1,2],[3,4])\nplt.show()",
"opts":["Line graph","Bar chart","Error","None"],
"ans":"Line graph"},

{"q":"Output?\nimport matplotlib.pyplot as plt\nplt.bar(['A','B'],[1,2])\nplt.show()",
"opts":["Bar chart","Pie chart","Histogram","Error"],
"ans":"Bar chart"},

{"q":"Output?\nimport matplotlib.pyplot as plt\nplt.hist([1,2,2,3])\nplt.show()",
"opts":["Histogram","Line plot","Error","None"],
"ans":"Histogram"},

{"q":"Output?\nimport matplotlib.pyplot as plt\nplt.pie([1,2,3])\nplt.show()",
"opts":["Pie chart","Bar chart","Error","None"],
"ans":"Pie chart"},

],

# ================= MEDIUM =================
"medium":[

{"q":"Output?\nimport numpy as np\narr = np.array([1,2,3,4])\nprint(arr[arr>2])",
"opts":["[3 4]","[1 2]","[2 3]","Error"],
"ans":"[3 4]"},

{"q":"Output?\nimport numpy as np\narr = np.arange(6).reshape(2,3)\nprint(arr.shape)",
"opts":["(2,3)","(3,2)","6","Error"],
"ans":"(2,3)"},

{"q":"Output?\nimport numpy as np\narr = np.array([1,2,3])\nprint(np.mean(arr))",
"opts":["2.0","3","1","Error"],
"ans":"2.0"},

{"q":"Output?\nimport numpy as np\narr = np.array([1,2,3])\nprint(np.max(arr))",
"opts":["3","2","1","Error"],
"ans":"3"},

{"q":"Output?\nimport numpy as np\narr = np.array([[1,2],[3,4]])\nprint(arr.flatten())",
"opts":["[1 2 3 4]","[[1 2 3 4]]","Error","None"],
"ans":"[1 2 3 4]"},

{"q":"Output?\nimport numpy as np\na = np.array([1,2])\nb = np.array([3,4])\nprint(np.concatenate((a,b)))",
"opts":["[1 2 3 4]","[4 6]","Error","None"],
"ans":"[1 2 3 4]"},

{"q":"Output?\nimport numpy as np\nx = np.array([1,2,3])\ny = np.array([2,4,6])\nprint(np.corrcoef(x,y)[0,1])",
"opts":["1.0","0.0","-1.0","Error"],
"ans":"1.0"},

{"q":"Output?\nimport numpy as np\narr = np.array([1,2,3])\nprint(np.std(arr))",
"opts":["0.816...","1.0","2.0","Error"],
"ans":"0.816..."},

{"q":"Output?\nimport matplotlib.pyplot as plt\nplt.xlabel('X')\nplt.ylabel('Y')\nplt.plot([1,2],[3,4])\nplt.show()",
"opts":["Graph with labels","Error","None","Bar chart"],
"ans":"Graph with labels"},

{"q":"Output?\nimport matplotlib.pyplot as plt\nplt.title('Test')\nplt.plot([1,2],[3,4])\nplt.show()",
"opts":["Graph with title","Error","None","Pie chart"],
"ans":"Graph with title"}

],

# ================= HARD =================
"hard":[

{"q":"Output?\nimport numpy as np\narr = np.array([1,2,3,4])\nprint(arr[1:3]*2)",
"opts":["[4 6]","[2 4]","Error","None"],
"ans":"[4 6]"},

{"q":"Output?\nimport numpy as np\narr = np.arange(9).reshape(3,3)\nprint(arr[:,1])",
"opts":["[1 4 7]","[0 1 2]","[3 4 5]","Error"],
"ans":"[1 4 7]"},

{"q":"Output?\nimport numpy as np\narr = np.array([1,2,3])\nprint(np.var(arr))",
"opts":["0.666...","1.0","2.0","Error"],
"ans":"0.666..."},

{"q":"Output?\nimport numpy as np\narr = np.array([3,1,2])\nprint(np.sort(arr))",
"opts":["[1 2 3]","[3 2 1]","Error","None"],
"ans":"[1 2 3]"},

{"q":"Output?\nimport numpy as np\narr = np.array([1,2,2,3])\nprint(np.unique(arr))",
"opts":["[1 2 3]","[1 2 2 3]","Error","None"],
"ans":"[1 2 3]"},

{"q":"Output?\nimport numpy as np\narr = np.array([[1,2],[3,4]])\nprint(np.sum(arr, axis=0))",
"opts":["[4 6]","[3 7]","[10]","Error"],
"ans":"[4 6]"},

{"q":"Output?\nimport numpy as np\narr = np.array([[1,2],[3,4]])\nprint(np.sum(arr, axis=1))",
"opts":["[3 7]","[4 6]","[10]","Error"],
"ans":"[3 7]"},

{"q":"Output?\nimport numpy as np\narr = np.array([1,2,3])\nprint(arr + arr)",
"opts":["[2 4 6]","[1 2 3 1 2 3]","Error","None"],
"ans":"[2 4 6]"},

{"q":"Output?\nimport numpy as np\narr = np.array([10,20,30])\nprint(arr[arr<25])",
"opts":["[10 20]","[30]","Error","None"],
"ans":"[10 20]"},

{"q":"Output?\nimport numpy as np\narr = np.array([1,2,3])\nprint(np.percentile(arr,50))",
"opts":["2.0","1.5","3.0","Error"],
"ans":"2.0"},

]
},
"pandas and differential equation":{

# ================= EASY =================

"easy":[

{"q":"What is a Pandas Series?",
"opts":["1D array","2D array","Matrix","Scalar"],
"ans":"1D array"},

{"q":"Which library is used for DataFrame?",
"opts":["pandas","numpy","matplotlib","scipy"],
"ans":"pandas"},

{"q":"What is DataFrame?",
"opts":["2D data structure","1D array","Graph","Function"],
"ans":"2D data structure"},

{"q":"Which function creates Series?",
"opts":["pd.Series()","pd.DataFrame()","np.array()","create()"],
"ans":"pd.Series()"},

{"q":"Which function creates DataFrame?",
"opts":["pd.DataFrame()","pd.Series()","np.array()","df()"],
"ans":"pd.DataFrame()"},

{"q":"Which method shows first rows?",
"opts":["head()","tail()","show()","first()"],
"ans":"head()"},

{"q":"Which method shows last rows?",
"opts":["tail()","head()","last()","end()"],
"ans":"tail()"},

{"q":"What does NaN represent?",
"opts":["Missing value","Zero","Error","String"],
"ans":"Missing value"},

{"q":"Which library solves differential equations?",
"opts":["scipy","numpy","pandas","matplotlib"],
"ans":"scipy"},

{"q":"What does odeint() do?",
"opts":["Solves ODE","Plots graph","Creates array","Sorts data"],
"ans":"Solves ODE"}

],

# ================= MEDIUM =================
"medium":[

{"q":"Output?\nimport pandas as pd\ns = pd.Series([1,2,3])\nprint(s[1])",
"opts":["1","2","3","Error"],
"ans":"2"},

{"q":"Output?\nimport pandas as pd\ndf = pd.DataFrame({'A':[1,2]})\nprint(df['A'])",
"opts":["Column A","Error","List","None"],
"ans":"Column A"},

{"q":"Output?\nimport pandas as pd\ndf = pd.DataFrame({'A':[1,2],'B':[3,4]})\nprint(df.shape)",
"opts":["(2,2)","(1,2)","(2,1)","Error"],
"ans":"(2,2)"},

{"q":"Which method fills missing values?",
"opts":["fillna()","dropna()","replace()","clean()"],
"ans":"fillna()"},

{"q":"Which method removes missing values?",
"opts":["dropna()","fillna()","delete()","remove()"],
"ans":"dropna()"},

{"q":"Output?\nimport pandas as pd\ndf = pd.DataFrame({'A':[1,2,3]})\nprint(df['A'].mean())",
"opts":["2.0","3","1","Error"],
"ans":"2.0"},

{"q":"Output?\nimport pandas as pd\ndf = pd.DataFrame({'A':[1,2,3]})\nprint(df['A'].max())",
"opts":["3","2","1","Error"],
"ans":"3"},

{"q":"What is groupby() used for?",
"opts":["Grouping data","Sorting","Filtering","Deleting"],
"ans":"Grouping data"},

{"q":"Output?\nfrom scipy.integrate import odeint\nimport numpy as np\ndef f(y,t): return -y\nt = np.linspace(0,1)\ny = odeint(f,1,t)\nprint(y[0])",
"opts":["[1.]","[0.]","Error","None"],
"ans":"[1.]"},

{"q":"Which function creates array in NumPy?",
"opts":["np.array()","pd.Series()","pd.DataFrame()","create()"],
"ans":"np.array()"}

],

# ================= HARD =================
"hard":[

{"q":"Output?\nimport pandas as pd\ns = pd.Series([10,20,30])\nprint(s[s>15])",
"opts":["20,30","10,20","Error","None"],
"ans":"20,30"},

{"q":"Output?\nimport pandas as pd\ndf = pd.DataFrame({'A':[1,2],'B':[3,4]})\ndf['C']=df['A']+df['B']\nprint(df['C'][0])",
"opts":["4","5","3","Error"],
"ans":"4"},

{"q":"Output?\nimport pandas as pd\ndf = pd.DataFrame({'A':[3,1,2]})\nprint(df.sort_values('A').iloc[0]['A'])",
"opts":["1","2","3","Error"],
"ans":"1"},

{"q":"Output?\nimport pandas as pd\ndf = pd.DataFrame({'Dept':['A','A','B'],'Marks':[50,60,70]})\nprint(df.groupby('Dept').mean().loc['A'][0])",
"opts":["55","60","50","Error"],
"ans":"55"},

{"q":"Output?\nimport pandas as pd\ns = pd.Series([1,None,3])\nprint(s.fillna(0)[1])",
"opts":["0","None","Error","1"],
"ans":"0"},

{"q":"Output?\nimport pandas as pd\ndf = pd.DataFrame({'A':[1,2,3]})\nprint(len(df))",
"opts":["3","2","1","Error"],
"ans":"3"},

{"q":"Output?\nimport numpy as np\nfrom scipy.integrate import odeint\n\ndef f(y,t): return -2*y\n\nt = np.linspace(0,1)\ny = odeint(f,1,t)\nprint(y[1][0] < 1)",
"opts":["True","False","Error","None"],
"ans":"True"},

{"q":"Output?\nimport pandas as pd\ndf = pd.DataFrame({'A':[1,2,3]})\nprint(df[df['A']>1].shape)",
"opts":["(2,1)","(1,2)","(3,1)","Error"],
"ans":"(2,1)"},

{"q":"Output?\nimport pandas as pd\ndf = pd.DataFrame({'A':[1,2,3]})\nprint(df.describe().iloc[1,0])",
"opts":["2.0","1.0","3.0","Error"],
"ans":"2.0"},

{"q":"Output?\nimport pandas as pd\ndf = pd.DataFrame({'A':[1,2],'B':[3,4]})\nprint(list(df.columns))",
"opts":["['A','B']","['B','A']","Error","None"],
"ans":"['A','B']"}
]
},
"module5": {

    "easy": [
        {
            "q": "Which module is used for random numbers?",
            "opts": ["random", "math", "numpy", "time"],
            "ans": "random"
        },
        {
            "q": "randint(1,5) returns?",
            "opts": ["1 to 5", "0 to 5", "1 to 6", "Error"],
            "ans": "1 to 5"
        },
        {
            "q": "random.choice() is used for?",
            "opts": ["Selecting item", "Sorting", "Loop", "Printing"],
            "ans": "Selecting item"
        },
        {
            "q": "random.random() gives?",
            "opts": ["0 to 1", "1 to 10", "0 to 10", "Error"],
            "ans": "0 to 1"
        },
        {
            "q": "random.shuffle() works on?",
            "opts": ["list", "int", "float", "str"],
            "ans": "list"
        },
        {
            "q": "Dice range?",
            "opts": ["1-6", "0-6", "1-5", "2-6"],
            "ans": "1-6"
        },
        {
            "q": "Coin toss uses?",
            "opts": ["choice", "randint", "loop", "input"],
            "ans": "choice"
        },
        {
            "q": "random.sample() returns?",
            "opts": ["unique values", "duplicates", "single value", "error"],
            "ans": "unique values"
        },
        {
            "q": "random.choice([1,2,3]) returns?",
            "opts": ["one value", "all values", "none", "error"],
            "ans": "one value"
        },
        {
            "q": "random module belongs to?",
            "opts": ["Python", "Java", "C++", "HTML"],
            "ans": "Python"
        }
    ],

    "medium": [
        {
            "q": "Output?\nimport random\nprint(random.randint(1,1))",
            "opts": ["1", "0", "Error", "None"],
            "ans": "1"
        },
        {
            "q": "Output?\nimport random\nprint(type(random.random()))",
            "opts": ["float", "int", "str", "Error"],
            "ans": "float"
        },
        {
            "q": "Output?\nimport random\nl=[1,2,3]\nrandom.shuffle(l)\nprint(len(l))",
            "opts": ["3", "2", "1", "Error"],
            "ans": "3"
        },
        {
            "q": "Output?\nimport random\nprint(random.choice([5]))",
            "opts": ["5", "Error", "None", "0"],
            "ans": "5"
        },
        {
            "q": "Output?\nimport random\nprint(random.randint(2,2))",
            "opts": ["2", "1", "Error", "0"],
            "ans": "2"
        },
        {
            "q": "random.random() range?",
            "opts": ["0-1", "1-2", "0-10", "Error"],
            "ans": "0-1"
        },
        {
            "q": "random.sample(range(1,5),2) returns?",
            "opts": ["2 unique values", "duplicates", "single value", "error"],
            "ans": "2 unique values"
        },
        {
            "q": "shuffle changes?",
            "opts": ["original list", "copy", "tuple", "string"],
            "ans": "original list"
        },
        {
            "q": "random.choice returns?",
            "opts": ["single value", "list", "tuple", "none"],
            "ans": "single value"
        },
        {
            "q": "randint includes endpoints?",
            "opts": ["Yes", "No", "Sometimes", "Error"],
            "ans": "Yes"
        }
    ],

    "hard": [
        {
            "q": "Output?\nimport random\nl=[1,2,3]\nprint(random.choice(l) in l)",
            "opts": ["True", "False", "Error", "None"],
            "ans": "True"
        },
        {
            "q": "Output?\nimport random\nprint(random.randint(1,3)>=1)",
            "opts": ["True", "False", "Error", "None"],
            "ans": "True"
        },
        {
            "q": "Output?\nimport random\nprint(isinstance(random.random(),float))",
            "opts": ["True", "False", "Error", "None"],
            "ans": "True"
        },
        {
            "q": "Output?\nimport random\nl=[1]\nrandom.shuffle(l)\nprint(l[0])",
            "opts": ["1", "0", "Error", "None"],
            "ans": "1"
        },
        {
            "q": "Output?\nimport random\nprint(random.choice(['a']))",
            "opts": ["a", "Error", "None", "0"],
            "ans": "a"
        },
        {
            "q": "Output?\nimport random\nprint(len([random.randint(1,5)]))",
            "opts": ["1", "5", "Error", "0"],
            "ans": "1"
        },
        {
            "q": "Output?\nimport random\nprint(type(random.randint(1,5)))",
            "opts": ["int", "float", "str", "Error"],
            "ans": "int"
        },
        {
            "q": "Output?\nimport random\nprint(random.randint(5,5))",
            "opts": ["5", "Error", "0", "None"],
            "ans": "5"
        },
        {
            "q": "Output?\nimport random\nprint(random.choice([True,False]) in [True,False])",
            "opts": ["True", "False", "Error", "None"],
            "ans": "True"
        },
        {
            "q": "Output?\nimport random\nprint(random.random()<1)",
            "opts": ["True", "False", "Error", "None"],
            "ans": "True"
        }
    ]
}
}

# =========================
# ROUTES
# =========================

# =========================
# MODULE ORDER
# =========================
module_order = [
    "basics",
    "functions",
    "numpy and matplotlib",
    "pandas and differential equation",
    "module5"
]

# =========================
# ROUTES
# =========================
@app.route('/')
def home():
    return render_template('index.html')

@app.route('/about')
def about():
    return render_template('about.html')
    
@app.route('/topic/<topic>')
def topic(topic):
    return render_template('topic.html', topic=topic)


@app.route('/learn/<topic>')
def learn(topic):

    if topic not in content:
        return "Topic not found"

    idx = module_order.index(topic)

    prev_topic = module_order[idx-1] if idx > 0 else None
    next_topic = module_order[idx+1] if idx < len(module_order)-1 else None

    return render_template(
        'learn.html',
        data=content[topic],
        topic=topic,
        prev_topic=prev_topic,
        next_topic=next_topic
    )


@app.route('/quiz/<topic>/<level>')
def quiz(topic, level):

    if topic not in questions_data:
        return "Topic not found"

    if level not in questions_data[topic]:
        return "Level not found"

    idx = module_order.index(topic)

    prev_topic = module_order[idx-1] if idx > 0 else None
    next_topic = module_order[idx+1] if idx < len(module_order)-1 else None

    return render_template(
        'quiz.html',
        questions=questions_data[topic][level],
        topic=topic,
        level=level,
        prev_topic=prev_topic,
        next_topic=next_topic
    )


@app.route('/result/<topic>/<level>', methods=['POST'])
def result(topic, level):

    if topic not in questions_data or level not in questions_data[topic]:
        return "Invalid data"

    questions = questions_data[topic][level]
    score = 0
    results = []

    for i, q in enumerate(questions):
        selected = request.form.get(str(i))
        correct = q["ans"]

        if selected == correct:
            score += 1

        results.append({
            "question": q["q"],
            "selected": selected,
            "correct": correct
        })

    idx = module_order.index(topic)

    prev_topic = module_order[idx-1] if idx > 0 else None
    next_topic = module_order[idx+1] if idx < len(module_order)-1 else None

    return render_template(
        'result.html',
        score=score,
        total=len(questions),
        results=results,
        topic=topic,
        level=level,
        prev_topic=prev_topic,
        next_topic=next_topic
    )
if __name__ == "__main__":
    app.run(debug=True)

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=10000)