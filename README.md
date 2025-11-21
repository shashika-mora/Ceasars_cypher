# Caesar Cipher Tool

A command-line interface (CLI) application written in Python that encrypts and decrypts text using the famous Caesar Cipher algorithm.

This project serves as my first Python project and a practical exercise in version control using Git and GitHub.

## 📋 Description

The Caesar Cipher is one of the simplest and most widely known encryption techniques. It is a type of substitution cipher in which each letter in the plaintext is replaced by a letter some fixed number of positions down the alphabet.

This tool allows users to:
- Encrypt messages by shifting letters forward.
- Decrypt messages by shifting letters backward.
- Handle both uppercase and lowercase letters while preserving punctuation and spaces.

## 🚀 Features

- **Interactive CLI:** specialized ASCII art header and user-friendly prompts.
- **Dual Modes:** Supports both Encryption ('e') and Decryption ('d').
- **Robust Input Handling:** Validates user inputs for modes and keys.
- **Exit Command:** Type `-caesar` at any prompt to safely exit the program.
- **Customizable Shift:** Choose any whole number as your shift key.

## 🛠️ Prerequisites

Before you begin, ensure you have met the following requirements:
- Python 3.x installed on your machine.
- The `art` library for the ASCII header.

## 📦 Installation

1. **Clone the repository:**
   ```bash
   git clone [https://github.com/shashika-mora/Ceasars_cypher.git](https://github.com/shashika-mora/Ceasars_cypher.git)
   cd Ceasars_cypher
   ```

2. **Install dependencies:**
    This project uses the `art` library for terminal graphics.

    ```bash
    pip install art
    ```

    **Troubleshooting PIP (Windows):**

      * *Ensure Python is installed:* PIP is typically included with modern Python installations (Python 3.4+). Verify Python installation by opening Command Prompt and typing:
        ```bash
        python
        ```
      * *Check if PIP is already installed:*
        ```bash
        pip --version
        ```
      * *Install PIP manually (if needed):*
        1.  Download the `get-pip.py` script from the official PyPA website.
        2.  Open Command Prompt and navigate to the directory where `get-pip.py` was downloaded.
        3.  Execute the script using:
            ```bash
            python get-pip.py
            ```

3.  **Verify File Structure:**
    Ensure your directory looks like this.

    > **Note:** You must rename your `logic.py` file to `cipher.py` for the import in `main.py` to work.

    ```text
    ├── main.py       # The entry point of the application
    ├── cipher.py     # Contains the caesar_cipher logic (formerly logic.py)
    └── README.md     # This documentation
    ```

## 💻 Usage

1.  Run the main script:

    ```bash
    python main.py
    ```

2.  Follow the on-screen prompts:

      - **Mode:** Enter `e` for encrypt or `d` for decrypt.
      - **Message:** Type the text you wish to process.
      - **Shift Key:** Enter an integer (e.g., 5, 12, 3).

3.  To quit the application at any time, type:

    ```text
    -caesar
    ```

## 🧩 Example

**Encryption:**

```text
Choose a mode (e/d): e
Enter your message: Hello World
Enter the shift key: 3

--- Result Encrypted Message---
Khoor Zruog
```

**Decryption:**

```text
Choose a mode (e/d): d
Enter your message: Khoor Zruog
Enter the shift key: 3

--- Result Decrypted Message---
Hello World
```

## 📂 Project Structure

  - **main.py:** Handles user interaction, inputs, and the main application loop.
  - **cipher.py:** Contains the core mathematical logic for shifting characters.

## 🤝 Contributing

Contributions, issues, and feature requests are welcome\! Feel free to check the issues page.

1.  Fork the project
2.  Create your feature branch (`git checkout -b feature/AmazingFeature`)
3.  Commit your changes (`git commit -m 'Add some AmazingFeature'`)
4.  Push to the branch (`git push origin feature/AmazingFeature`)
5.  Open a Pull Request

## 📝 License

Distributed under the MIT License. See `LICENSE` for more information.

## 👤 Author

**Shashika-mora**

  - GitHub: [@shashika-mora](https://github.com/shashika-mora)