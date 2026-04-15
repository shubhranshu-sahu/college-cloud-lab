from fastapi import FastAPI

# Initialize the FastAPI application
app = FastAPI(
    title="Simple API",
    description="A simple FastAPI backend for demonstration purposes.",
    version="1.0.0"
)

# Route 1: Root endpoint
@app.get("/")
def read_root():
    # Returns a simple welcome message
    return {"message": "Welcome to the Simple FastAPI Backend!"}

# Route 2: Status endpoint
@app.get("/status")
def get_status():
    # Returns the current status of the API
    return {"status": "success", "service": "running"}

# Route 3: Users endpoint
@app.get("/users")
def get_users():
    # Returns a static list of mock users
    return {
        "users": [
            {"id": 1, "name": "Shubhranshu Sahu"},
            {"id": 2, "name": "Purvi Parashar"},
            {"id": 3, "name": "Samia Khan"},
            {"id": 4, "name": "Uday Verma"}
        ]
    }

# Route 4: Items endpoint
@app.get("/items")
def get_items():
    # Returns a static list of mock items
    return {
        "items": [
            {"item_id": 101, "name": "Breadboard"},
            {"item_id": 102, "name": "555 Timer IC"},
            {"item_id": 103, "name": "NodeMCU ESP32"},
            {"item_id": 104, "name": "Arduino Uno"}
        ]
    }
