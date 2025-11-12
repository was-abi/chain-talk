# How to Replace the Poem Generator with a "Plot Twist Generator"

**Goal:** We are going to change one of your chatbot's features. Instead of generating poems, it will now generate creative plot twists for story setups! This will replace the existing "poem generator" part of your chatbot.

**What You'll Need:**
*   Your LangChain Chatbot project open on your computer.
*   A text editor (like Notepad, or the code editor you use, like VS Code).

---

## Step-by-Step Instructions

### Step 1: Open the Backend File (`api/app.py`)

1.  On your computer, find the folder for your project: `d:/Projects/Langchain_Chatbot`.
2.  Inside that folder, find the folder named `api`.
3.  Inside the `api` folder, find the file named `app.py`.
4.  **Right-click** on `app.py` and choose "Open with" and then select your text editor (e.g., VS Code, Notepad, etc.).

### Step 2: Find the Old "Poem" Instructions

1.  In the `api/app.py` file, look for the section that defines the prompt for poems. It will be a line that starts with `prompt2 = ...`.
2.  The current prompt for the poem looks something like this (you might see a small typo "wiht" instead of "with"):
    ```python
    prompt2 = ChatPromptTemplate.from_template("Write me a poem about {topic} wiht 100 words")
    ```
3.  We are going to replace this entire line.

### Step 3: Replace with New "Plot Twist" Instructions

1.  **Delete the old poem prompt line:** Find and delete the line:
    ```python
    prompt2 = ChatPromptTemplate.from_template("Write me a poem about {topic} wiht 100 words")
    ```
2.  **Copy the new plot twist prompt:** Copy the code line below exactly as it is:
    ```python
    prompt2 = ChatPromptTemplate.from_template(
        "You are a master of plot twists. Given a simple story setup: {topic}, generate a surprising and unexpected plot twist. Explain the twist in a few sentences. Make it clever and change the direction of the story significantly."
    )
    ```
3.  **Paste the new plot twist prompt:** Place your cursor where you deleted the old poem prompt line and **paste** the new code you just copied.

### Step 4: Update the API Route Name

1.  Now, we need to tell the computer that this new prompt has a new name for the web address.
2.  Scroll down in `api/app.py` to where you see `add_routes` for the poem. It will look like this:
    ```python
    add_routes(
        app,
        prompt2 | llm_openrouter,
        path="/openrouter-poem"
    )
    ```
3.  **Change the path:** We need to change `path="/openrouter-poem"` to `path="/plot-twist"`.
4.  The updated block should look like this:
    ```python
    add_routes(
        app,
        prompt2 | llm_openrouter,
        path="/plot-twist"
    )
    ```
5.  **Save the `api/app.py` file.**

### Step 5: Open the Frontend File (`api/client.py`)

1.  Go back to your file explorer.
2.  Inside the `api` folder, find the file named `client.py`.
3.  **Right-click** on `client.py` and open it with your text editor.

### Step 6: Change the Input Box Text for the Plot Twister

1.  In the `api/client.py` file, look for the line that creates the input box for poems. It will be:
    ```python
    input_text2 = st.text_input("Enter a topic for a poem:")
    ```
2.  **Replace that entire line** with this new line, which changes the text that appears in the box:
    ```python
    input_text2 = st.text_input("Enter a story setup for a plot twist:")
    ```

### Step 7: Update the API Call in the Frontend

1.  Now, we need to tell the frontend to call the new plot twist address instead of the old poem address.
2.  Look for the function `get_openrouter_response`. Inside this function, find the line that starts with `response = requests.post(`.
3.  The current URL in that line will be: `"http://localhost:8000/openrouter-poem/invoke"`
4.  **Change this URL** to: `"http://localhost:8000/plot-twist/invoke"`
5.  The updated line should look like this:
    ```python
    response = requests.post(
        "http://localhost:8000/plot-twist/invoke",
        json = {'input' : {'topic': input_text}}
    )
    ```

### Step 8: Update the Display Text for the Plot Twister

1.  Finally, let's change the text that appears above the generated plot twist.
2.  Look for the line that says `st.subheader("Generated Poem:")`. It will be inside the `if input_text2:` block.
3.  **Replace that line** with:
    ```python
    st.subheader("Generated Plot Twist:")
    ```

### Step 9: Save the Frontend File

1.  **Save the `api/client.py` file.**

### Step 10: Run the Updated Chatbot Application

1.  **Close any existing chatbot windows** that might be running (both the API server and the Streamlit app).
2.  Open a new command prompt or terminal window.
3.  Navigate to your project folder by typing:
    ```bash
    cd d:/Projects/Langchain_Chatbot
    ```
4.  **First, start the API server:**
    ```bash
    uv run uvicorn api.app:app --reload
    ```
    *Leave this terminal window open and running.* You should see it say the server is running on `http://localhost:8000`.

5.  **Open a *second* new command prompt or terminal window.**
6.  In the second window, navigate to your project folder again:
    ```bash
    cd d:/Projects/Langchain_Chatbot
    ```
7.  **Start the Streamlit frontend:**
    ```bash
    streamlit run api/client.py
    ```
8.  Your web browser should open or switch to a page showing your chatbot. You should now see two input boxes: one for essays and a new one that says "Enter a story setup for a plot twist:".

### Step 11: Test Your Plot Twist Generator!

1.  In the new "Enter a story setup for a plot twist:" input box, type something like:
    *   "A detective is about to arrest the butler for the murder of the wealthy lord."
    *   "A hero is about to defuse the bomb with 10 seconds left."
    *   "Two best friends find a mysterious treasure map."
2.  Press Enter.
3.  Below the input box, you should see "Generated Plot Twist:" followed by a surprising twist for your story!

---

## Troubleshooting (If Something Goes Wrong)

*   **If the API server doesn't start or gives an error:**
    *   Double-check that you saved the `api/app.py` file.
    *   Carefully review Steps 3 and 4 to make sure you replaced the prompt and updated the route path correctly.
*   **If the Streamlit app doesn't open or gives an error:**
    *   Double-check that you saved the `api/client.py` file.
    *   Carefully review Steps 6, 7, and 8 to make sure you changed the input text, the API URL, and the display text correctly.
*   **If the API server starts but the Streamlit app says it can't connect:**
    *   Make sure the API server is running *before* you start the Streamlit app.
    *   Ensure the URL in the `get_openrouter_response` function (`"http://localhost:8000/plot-twist/invoke"`) is correct.
*   **If the chatbot opens but the new input box or text doesn't appear:**
    *   You might be looking at the wrong `client.py` file. Make sure you edited `api/client.py`.
    *   Ensure you pressed "Refresh" or "Reload" in your web browser.

Congratulations! You've successfully replaced the poem generator with a fun "Plot Twist Generator"!
