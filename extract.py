import os
import re

input_file = input("Enter input file path: ").strip()
output_file = input("Enter output file name: ").strip()

# Check if file exists BEFORE opening
if not os.path.exists(input_file):
    print("\n❌ File not found!")
    print("👉 Make sure the file exists and path is correct.")
else:
    with open(input_file, "r") as file:
        content = file.read()

    email_pattern = r'[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]+'
    emails = re.findall(email_pattern, content)

    unique_emails = sorted(set(emails))

    with open(output_file, "w") as file:
        for email in unique_emails:
            file.write(email + "\n")

    print("\n✅ Done!")
    print(f"Found: {len(emails)} emails")
    print(f"Saved: {len(unique_emails)} unique emails")