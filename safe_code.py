# safe_code.py — no secrets here, this commit should be ALLOWED

def add(a, b):
    return a + b

def greet(name):
    print(f"Hello, {name}!")

if __name__ == "__main__":
    greet("world")
    print(add(1, 2))
