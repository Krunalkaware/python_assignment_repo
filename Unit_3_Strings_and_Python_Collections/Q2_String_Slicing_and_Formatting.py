full_name = input("Enter your full name: ").strip()
email = input("Enter your email address: ").strip()
mobile = input("Enter your mobile number: ").strip()

name_parts = full_name.split()
first_name = name_parts[0] if len(name_parts) > 0 else ""
last_name = name_parts[-1] if len(name_parts) > 1 else ""

reversed_name = full_name[::-1]

email_parts = email.split("@")
username = email_parts[0] if len(email_parts) > 0 else ""
domain = email_parts[1] if len(email_parts) > 1 else ""

last_four = mobile[-4:]

print("\n----- STUDENT INFORMATION -----")
print(f"Full name     : {full_name}")
print(f"First name    : {first_name}")
print(f"Last name     : {last_name}")
print(f"Reversed name : {reversed_name}")
print(f"Email username: {username}")
print(f"Email domain  : {domain}")
print(f"Last 4 digits : {last_four}")

print("Using format(): Name = {}, Email = {}".format(full_name, email))
print("Using % formatting: Mobile = %s" % mobile)

if full_name:
    print("First character (index 0):", full_name[0])
    print("Last character (index -1):", full_name[-1])
