import mongoengine as me
import os
from dotenv import load_dotenv
from datetime import datetime

# Load .env file
load_dotenv()

# Get Mongo URI
mongo_uri = os.getenv("MONGO_URI")
print("Using MONGO_URI:", mongo_uri)

# Connect to DB
me.connect(host=mongo_uri)

# Check connection
conn = me.get_connection()
print("Connected! Databases before insert:", conn.list_database_names())

# ----------------------------
# Models
# ----------------------------
class User(me.Document):
    user_id = me.StringField(required=True, unique=True)  # unique username
    created_at = me.DateTimeField(default=datetime.utcnow)

class WaterLog(me.Document):
    user = me.ReferenceField(User, required=True)         # link to User
    username = me.StringField(required=True)              # copy username for quick lookup
    date = me.DateTimeField(default=datetime.utcnow)
    intake_ml = me.IntField(required=True)

# ----------------------------
# Disabled manual input
# ----------------------------
# user_name = input("Enter your name: ")
# water_intake = int(input("Enter water intake (ml): "))

# Example usage instead of input:
# log_intake("bhargav", 500)
# log_intake("prit", 1000)

# ----------------------------
# Helper functions
# ----------------------------
def log_intake(username: str, intake_ml: int):
    """Create or reuse a user and log water intake"""
    user_obj = User.objects(user_id=username).first()
    if not user_obj:
        user_obj = User(user_id=username).save()

    water_log = WaterLog(user=user_obj, username=user_obj.user_id, intake_ml=intake_ml).save()
    print(f"✅ Logged {intake_ml}ml for {username} at {water_log.date}")
    return water_log

def get_intake_history(username: str):
    """Retrieve and format water intake history for a user"""
    user_obj = User.objects(user_id=username).first()
    if not user_obj:
        return f"No user found with name {username}"
    
    logs = WaterLog.objects(user=user_obj).order_by("-date")
    history_lines = [f"- {log.date} → {log.intake_ml} ml" for log in logs]
    return f"Water Intake History for {username}:\n" + "\n".join(history_lines)

# ----------------------------
# Example test (no inputs needed)
# ----------------------------
print("Databases after insert:", conn.list_database_names())

# Add logs programmatically
log_intake("bhargav", 500)
log_intake("prit", 1000)

# Fetch history
print(get_intake_history("bhargav"))
print(get_intake_history("prit"))
