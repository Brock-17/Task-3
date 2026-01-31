import sqlite3

def login(username, password):
    # VULNERABILITY: SQL Injection
    # The query is constructed using string concatenation/f-strings without sanitization.
    query = f"SELECT * FROM users WHERE username = '{username}' AND password = '{password}'"
    
    print(f"Executing query: {query}")
    
    # Simulate DB connection
    # conn = sqlite3.connect('users.db')
    # cursor = conn.cursor()
    # cursor.execute(query)
    # ...
    
    if "admin" in username and "pass" in password: # Mock logic
        return True
    return False

def user_input():
    # VULNERABILITY: Hardcoded credentials
    print("Welcome to the Vulnerable App")
    u = input("Username: ")
    p = input("Password: ")
    
    if login(u, p):
        print("Login Successful!")
    else:
        print("Login Failed.")

if __name__ == "__main__":
    user_input()
