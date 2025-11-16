#   <ins> Slides 1, 2, 3, 4 </ins>

### <ins> Topics </ins>
Of course! Welcome to the world of programming. It's an incredibly rewarding skill to learn. Let's break down these core concepts in a simple, beginner-friendly way.

### 🖥️ Hardware

Think of **hardware** as the physical, "touchable" parts of a computer. If you can kick it, it's hardware.

*   **Central Processing Unit (CPU):** This is the **brain** of the computer. It follows instructions, does calculations, and manages the other components. When people talk about a computer's "processor," this is it.
*   **Memory (RAM):** This is the computer's **short-term memory** or "workbench." When you open a program or a file, it gets loaded into RAM so the CPU can work with it quickly. It's very fast, but it's also **temporary**—when you turn off the computer, everything in RAM is erased.
*   **Storage (Hard Drive / SSD):** This is the computer's **long-term memory** or "filing cabinet." This is where your operating system, programs, photos, and documents live permanently, even when the computer is off. It's slower than RAM but has much more space.
*   **Input/Output Devices:** These are how you talk to the computer and how it talks back to you.
    *   **Input:** Keyboard, mouse, microphone (you put data *in*).
    *   **Output:** Monitor, speakers, printer (the computer gives data *out*).

**Simple Analogy:** Building a Lego set.
*   The **CPU** is you, following the instructions.
*   **RAM** is your table, where you spread out the pieces you're currently using.
*   **Storage** is the box where you keep all the Lego pieces when you're done.

---

### 🖲️ Software

**Software** is the set of instructions that tells the hardware what to do. It's all the programs and code that run on the computer. You can't physically touch it.

There are two main types:
1.  **System Software:** The most important program that manages the computer itself. The **Operating System (OS)** like Windows, macOS, or Linux is system software. It controls the hardware, lets you run other programs, and manages your files.
2.  **Application Software:** These are the programs you use to get things done. Your web browser (Chrome, Firefox), a word processor (Microsoft Word), a game, and the Python program you will write are all application software.

**The Relationship:** Hardware without software is like a body without a brain. It has all the parts but doesn't know what to do. Software needs hardware to run on.

---

### 💾 How Computers Store Data

At the most fundamental level, computers only understand two things: **ON** and **OFF**. We represent this with two numbers: **1** for ON and **0** for OFF.

*   **Bit:** A single **1** or **0**. This is the smallest piece of data.
*   **Byte:** A group of 8 bits (e.g., `10110101`). One byte is enough to store a single character, like the letter 'A' or the number '7'.

Everything you see on a computer—every photo, song, video, and document—is stored as a massive, complex series of these 1s and 0s.

*   **Text:** Each letter, number, and symbol is assigned a unique code (called ASCII or Unicode) that the computer translates into binary.
*   **Images:** A picture is broken down into millions of tiny dots called pixels. The color of each pixel is stored as a number, which is stored in binary.
*   **Numbers:** The numbers you and I use (1, 42, 3.14) are converted into their binary equivalents for the computer to process.

---

### 🚀 How a Program Works

A **program** is just a list of instructions for the computer to follow, step-by-step.

1.  **You Write the Code:** You write instructions in a **programming language** (like Python). This is a language that is easier for humans to understand than the computer's native language of 1s and 0s.
    ```python
    # This is a simple Python program
    name = input("What is your name? ")
    print("Hello, " + name + "!")
    ```
2.  **The Computer Translates It:** Since the computer only understands 1s and 0s (called **machine code**), a special program called an **interpreter** or **compiler** translates your human-readable code into machine code.
3.  **The CPU Executes It:** The CPU fetches the machine code instructions one by one from RAM and carries them out. In our example, it would:
    *   Display the question on the screen.
    *   Wait for you to type your name and press Enter.
    *   Take the name you typed, put it into the message "Hello, [name]!", and display it on the screen.

---

### 🐍 Using Python

Python is a fantastic first programming language because its syntax (the rules for writing it) is clear and readable, almost like English.

**Key Concepts to Get You Started:**

*   **The Print Function:** This is how you tell the computer to *output* text.
    ```python
    #./Codes/printStatement.py
    print("Hello, World!")
    ```
    When you run this, the screen will show: `Hello, World!`

*   **Variables:** A variable is like a labeled box where you can store a piece of data. You give the box a name and put a value inside it.
    ```python
    #./Codes/variables.py
    message = "Welcome to Python!"  # Stores text
    age = 25                        # Stores a number
    print(message)                  # Prints what's inside the 'message' box
    ```

*   **Input Function:** This is how you get data *from* the user.
    ```python
    #./Codes/inputFunction.py
    user_name = input("Enter your name: ")
    print("Nice to meet you, " + user_name)
    ```

*   **Basic Math:** You can use Python just like a calculator.
    ```python
    #./Codes/basicMath.py
    x = 5
    y = 3
    sum = x + y
    print(sum)  # This will print '8'
    ```
---