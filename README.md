# LangChain Basic Project

This repository contains a basic Streamlit app using LangChain and a local Llama-2-7B-Chat model for blog generation.

## Project Structure
- `app.py` — Main Streamlit application
- `requirements.txt` — Python dependencies
- `.gitignore` — Files and folders to exclude from git

## Setup Instructions

### 1. Clone the Repository
```sh
git clone https://github.com/PrachiVedant/langchain_basic_projects.git
cd langchain_basic_projects
```

### 2. Create and Activate a Virtual Environment
```sh
python -m venv v_env
# On Windows:
v_env\Scripts\activate
# On Mac/Linux:
source v_env/bin/activate
```

### 3. Install Dependencies
```sh
pip install -r requirements.txt
```


### 4. Download the Llama-2-7B-Chat GGML Model from Hugging Face
1. Go to [TheBloke/Llama-2-7B-Chat-GGML](https://huggingface.co/TheBloke/Llama-2-7B-Chat-GGML/tree/main)
2. Download the desired `.bin` file (e.g., `llama-2-7b-chat.ggmlv3.q8_0.bin`).
3. Create a `models/` directory in your project folder if it doesn't exist.
4. Move the downloaded `.bin` file into the `models/` directory.
5. Your code should reference the model like this:
   ```python
   llm = CTransformers(
       model="./models/llama-2-7b-chat.ggmlv3.q8_0.bin",
       model_type="llama",
       # ...other params
   )
   ```

### 5. Run the Streamlit App
```sh
streamlit run app.py
```

## Notes
- The model files are large and are not included in this repository. Follow the steps above to download them locally.
- Do not commit model files or your virtual environment to git.
- You do NOT need to use the `transformers` or `huggingface_hub` libraries for GGML models.

## Troubleshooting
- If you see errors about missing model files, ensure you have downloaded the `.bin` file to the correct path (e.g., `./models/llama-2-7b-chat.ggmlv3.q8_0.bin`).
- If you see errors about large files when pushing to GitHub, make sure your `.gitignore` is set up correctly and you have removed large files from git tracking.

---

Feel free to open an issue if you have questions or need help!
