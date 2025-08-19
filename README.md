# File Handling and Exception Handling – Python Project

📄 Description

This project demonstrates file handling and exception handling in Python. It includes:
- Writing content to different types of files
- Reading file content
- Handling cases where a file may not exist

🧪 Features

✅ Writing to Files
The script writes content into:
- output.txt
- output.pdf
- musa.docx

Example written content:
- Plain text: "king"
- Comma-separated text in uppercase: "COUNTRY,TOWN,VILLAGE"

✅ Reading from a File
The user is prompted to enter a file name. The script attempts to open and read it.

✅ Exception Handling
If the file does not exist, the program gracefully handles the error using a try-except block and notifies the user.

-🧠 Skills Demonstrated
- Using open(), read(), and write() methods
- File modes: "r" (read), "w" (write)
- Using try-except-finally for error handling
- String manipulation with .upper()

📂 How to Run

1. Clone or download this repository.
2. Run the script with Python:
bash
python file_handling.py

3. Follow the prompt to enter a filename to read.

---

📌 Notes
 Ensure the file you attempt to read actually exists to avoid the FileNotFoundError.
- The writing sections are commented out — you can uncomment them for testing.

