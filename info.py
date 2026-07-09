from datetime import datetime

# Replace these placeholders with your actual information
name = "Your Name"
register_number = "12345678"
department = "Computer Science and Engineering"

# Get the current date and time
current_time = datetime.now().strftime("%Y-%m-%d %H:%M:%S")

# Display the information
print("=" * 40)
print("DEVELOPER INFORMATION")
print("=" * 40)
print(f"Name:            {name}")
print(f"Register Number: {register_number}")
print(f"Department:      {department}")
print(f"Date and Time:   {current_time}")
print("=" * 40)
