# Unit 3 - Q2: String Slicing and String Formatting

full_name = input("Enter your full name: ").strip()
email = input("Enter your email address: ").strip()
mobile = input("Enter your mobile number: ").strip()

# Split the name into parts. First and last parts are used here.
name_parts = full_name.split()
first_name = name_parts[0] if len(name_parts) > 0 else ""
last_name = name_parts[-1] if len(name_parts) > 1 else ""

# Reverse the full name using slicing.
reversed_name = full_name[::-1]

# Split email into username and domain.
email_parts = email.split("@")
username = email_parts[0] if len(email_parts) > 0 else ""
domain = email_parts[1] if len(email_parts) > 1 else ""

# Last four digits using slicing.
last_four = mobile[-4:]

print("\n----- STUDENT INFORMATION -----")
print(f"Full name     : {full_name}")
print(f"First name    : {first_name}")
print(f"Last name     : {last_name}")
print(f"Reversed name : {reversed_name}")
print(f"Email username: {username}")
print(f"Email domain  : {domain}")
print(f"Last 4 digits : {last_four}")

# Other formatting techniques.
print("Using format(): Name = {}, Email = {}".format(full_name, email))
print("Using % formatting: Mobile = %s" % mobile)

# Positive and negative indexing.
if full_name:
    print("First character (index 0):", full_name[0])
    print("Last character (index -1):", full_name[-1])
