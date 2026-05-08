# SHA-256 Hash Generation using Python

import hashlib

print("*** SHA-256 HASH GENERATOR ***")
print("--------------------------------")

while True:
    
    # Get input from user
    text = input("\nEnter the text to hash:\n")
    
    # Convert text into SHA-256 hash
    hash_object = hashlib.sha256(text.encode())
    sha256_hash = hash_object.hexdigest()
    
    # Display result
    print("\nInput Text:")
    print(text)
    
    print("\nSHA-256 Hash:")
    print(sha256_hash)
    
    print("--------------------------------")
    
    # Ask user to continue or stop
    choice = input("\nEnter another text to hash? (y/n): ")
    
    if choice.lower() != 'y':
        print("\nThank you!")
        break