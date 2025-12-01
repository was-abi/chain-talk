# How to Dockerize Your API Server and Deploy to Render

**Goal:** We are going to package your `api/app.py` (the FastAPI server) into a Docker container. This will make it easy to deploy to Render, a cloud platform that can host your application for the world to see!

**What is Docker? (Simple Explanation)**
Imagine you want to ship a cake. You wouldn't just throw the cake mix, oven, and recipe in a box. You'd bake the cake first and then put the *finished cake* in a special, sealed container (like a cake box) that protects it and ensures it looks and tastes the same no matter where it's shipped.
Docker does the same for your application. It takes your code, all its needs (like Python and your libraries), and packages them into a "container." This container can then run on any computer (like Render's servers) without any fuss.

**What You'll Need:**
*   Your LangChain Chatbot project open on your computer.
*   A text editor (like Notepad, or VS Code).
*   Docker installed on your computer. If you're not sure, open a terminal or command prompt and type `docker --version`. If you see a version number, you're good to go! If not, you'll need to install Docker Desktop from the official website.

---

## Step-by-Step Instructions

### Step 1: Create the `Dockerfile`

1.  On your computer, find the folder for your project: `d:/Projects/Langchain_Chatbot`.
2.  **Right-click** in an empty space inside this folder and select "New" -> "Text Document".
3.  Rename this new text file to exactly `Dockerfile` (no `.txt` at the end!). You might need to confirm the file name change if Windows warns you.
4.  **Right-click** on the `Dockerfile` and choose "Open with" and then select your text editor.
5.  **Copy and paste the following text into your `Dockerfile`**:

    ```dockerfile
    # Use an official Python runtime as a parent image
    FROM python:3.13-slim

    # Set the working directory in the container
    WORKDIR /code

    # Copy the dependencies file first to leverage Docker cache
    COPY uv.lock ./

    # Install uv
    RUN pip install uv

    # Copy the rest of the application code into the container
    COPY . .

    # Install Python dependencies
    RUN uv pip install --no-cache-dir -e .

    # Make port 8000 available to the world outside this container
    EXPOSE 8000

    # Define environment variable
    ENV LANGCHAIN_TRACING_V2=true
    # Note: We won't copy the .env file here. Render will provide these as environment variables.

    # Command to run the application
    CMD ["uvicorn", "api.app:app", "--host", "0.0.0.0", "--port", "8000", "--reload"]
    ```
6.  **Save the `Dockerfile`**.

### Step 2: Create a `.dockerignore` file

This file tells Docker which files to *ignore* when it's building your application package. This keeps the image small and clean.

1.  In the same `d:/Projects/Langchain_Chatbot` folder, create another new text file.
2.  Rename it to `.dockerignore` (the dot at the beginning is important!).
3.  **Right-click** on `.dockerignore` and open it with your text editor.
4.  **Copy and paste the following text into your .dockerignore file**:

    ```
    # Git files
    .git
    .gitignore

    # Python cache
    __pycache__/
    *.pyc
    .python-version

    # Environment variables
    .env

    # Documentation
    README.md
    task.md
    task_deploy_api.md

    # Other
    uv.lock
    requirements.txt
    .DS_Store
    ```
5.  **Save the `.dockerignore` file**.

### Step 3: Build Your Docker Image (Test Locally)

This step creates the "cake box" (the Docker image) for your app.

1.  Open a new command prompt or terminal window.
2.  Navigate to your project folder:
    ```bash
    cd d:/Projects/Langchain_Chatbot
    ```
3.  Run the build command. This might take a few minutes the first time as it downloads necessary components:
    ```bash
    docker build -t langchain-api-server .
    ```
    *   `docker build`: The command to build an image.
    *   `-t langchain-api-server`: This gives your image a name (`langchain-api-server`).
    *   `.`: This tells Docker to look for the `Dockerfile` in the current directory.

### Step 4: Run Your Docker Container (Test Locally)

This step starts your application *inside* the Docker container.

1.  In the same terminal window (after the build is successful), run this command:
    ```bash
    docker run -p 8000:8000 langchain-api-server
    ```
    *   `docker run`: The command to run a container.
    *   `-p 8000:8000`: This "publishes" port 8000 from your computer to port 8000 inside the container. This lets you access your app on `http://localhost:8000`.
    *   `langchain-api-server`: The name of the image you want to run.
2.  You should see output from Uvicorn, indicating that your server is running. Open your web browser and go to `http://localhost:8000`. You should see your FastAPI welcome page! You can also check `http://localhost:8000/docs` for the API documentation.
3.  **To stop the container**, go back to the terminal window and press `Ctrl + C`.

### Step 5: Prepare for Render Deployment

Now that your Docker image works locally, let's get it ready for Render.

1.  **Create a Render Account:** Go to [https://render.com/](https://render.com/) and sign up for a free account.
2.  **Connect Your GitHub:** Render will likely ask you to connect your GitHub account. Make sure your `Langchain_Chatbot` project is pushed to a GitHub repository.
3.  **Ensure Your Code is on GitHub:** If you haven't already, push your `Dockerfile`, `.dockerignore`, and all your project code to your GitHub repository.

### Step 6: Deploy to Render

1.  **Log in to Render** and click the **"New +"** button in the top right, then select **"Web Service"**.
2.  **Connect Your Repository:** Select the GitHub repository where your `Langchain_Chatbot` project is stored.
3.  **Name Your Service:** Give your service a name (e.g., "langchain-chatbot-api").
4.  **Root Directory:** If your `api/app.py` is in a subfolder (like `api/`), enter `api` in the "Root Directory" field. If it's in the root, leave it blank.
5.  **Builder Settings:**
    *   **Runtime:** Render should automatically detect that you're using Docker because of the `Dockerfile`. It should say "Docker".
    *   **Build Command:** Render will usually auto-fill this. It should be something like `docker build -t my-render-app .` or similar. You can often leave this as is.
    *   **Start Command:** This is important! Render needs to know how to start your app. Enter this exactly:
        ```bash
        uvicorn api.app:app --host 0.0.0.0 --port 10000
        ```
        *   `--host 0.0.0.0`: Tells your app to listen on all network interfaces (necessary for Render).
        *   `--port 10000`: Render expects web services to run on this port.
6.  **Instance Type:** You can start with the **Free** tier for testing.
7.  **Environment Variables (CRITICAL STEP):**
    *   Scroll down to the "Environment Variables" section.
    *   Click "Add Environment Variable".
    *   You need to add the same variables that were in your local `.env` file:
        *   **Name:** `OPENROUTER_API_KEY` **Value:** `your_actual_openrouter_api_key_here`
        *   **Name:** `GEMINI_API_KEY` **Value:** `your_actual_gemini_api_key_here`
        *   **Name:** `LANGSMITH_API_KEY` **Value:** `your_actual_langsmith_api_key_here`
    *   **Important:** Use the real API key values here, not the placeholder text.
8.  **Create Web Service:** Click the "Create Web Service" button at the bottom.

Render will now build your Docker image and deploy your application. This can take a few minutes. You can watch the progress in the "Logs" tab. Once it's "Live," you'll be given a URL (e.g., `https://langchain-chatbot-api.onrender.com`) where your API server is running!

### Step 7: Test Your Deployed API

1.  Open the URL provided by Render in your web browser. You should see your FastAPI welcome page.
2.  To test your API endpoints, you can append `/docs` to the URL (e.g., `https://langchain-chatbot-api.onrender.com/docs`). You should see the Swagger UI for your API.
3.  **Note:** Your Streamlit frontend (`api/client.py`) is still running locally. To make it work with the deployed API, you would need to deploy it to Render as well and update the URLs in `api/client.py` from `http://localhost:8000` to your new Render API URL.

---

## Troubleshooting (If Something Goes Wrong)

*   **If the Docker build fails:**
    *   Double-check that you saved the `Dockerfile` and `.dockerignore` files correctly.
    *   Make sure there are no typos in the text you copied into the files.
    *   Ensure your project structure is correct.
*   **If the Docker container doesn't start locally:**
    *   Make sure no other application is already using port 8000 on your computer.
    *   Check the terminal output for error messages from Docker.
*   **If the deployment on Render fails:**
    *   **Check the Logs!** The Logs tab in your Render service is your best friend. It will show you detailed error messages from the build process or when your app tries to start.
    *   Common issues are missing environment variables (API keys) or incorrect Start Commands.
*   **If your app is "Live" but the endpoints don't work:**
    *   Check the logs for runtime errors.
    *   Ensure all your environment variables (API keys) are correctly set in the Render dashboard.

Congratulations! You've successfully Dockerized your API and deployed it to Render!
