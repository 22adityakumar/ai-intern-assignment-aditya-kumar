# Simple LLM Console Client

This is a Python-based script that allows a user to ask questions in the console and receive answers from a state-of-the-art Large Language Model (LLM) using a free API.

## What this script does

1. **User Input:** Prompts the user to type a question into the terminal.
2. **API Interaction:** Sends that text to the Hugging Face Inference API.
3. **Processing:** Uses a pre-trained model (zephyr-7b-beta) to generate a relevant response.
4. **Console Output:** Prints the AI's response clearly back to the user.

## Why Hugging Face Inference API?

I chose the **Hugging Face Inference API** for the following reasons:

* **Zero Cost:** It provides a generous free tier for developers to test models without a credit card.
* **Model Variety:** It gives access to thousands of open-source models (like Mistral, Llama, and Gemma).
* **Ease of Use:** The `huggingface_hub` Python library is well-documented and much simpler than writing raw `requests` code.
* **Reliability:** Hugging Face is the industry standard for hosting and sharing open-source AI models.

## Setup Instructions

### 1. Prerequisites

* Python 3.8 or higher installed on your machine.
* A free account on [Hugging Face](https://huggingface.co/).

### 2. Get your API Token

1. Log in to Hugging Face.
2. Go to **Settings** > **Access Tokens**.
3. Click **Create new token**, give it a name, select the **Read** role, and copy the token (it starts with `hf_...`).

### 3. Install Dependencies

Run the following command in your terminal to install the necessary library:

```bash
pip install huggingface_hub
```

---

## 🚀 Running the Script

To keep your token secure, it is recommended to set it as an environment variable before running the script.

### 🐧 macOS / Linux

```bash
export HF_TOKEN="your_token_here"
python main.py
```

---

### 🪟 Windows (Command Prompt)

```cmd
set HF_TOKEN=your_token_here
python main.py
```

---

### 🪟 Windows (PowerShell)

```powershell
$env:HF_TOKEN="your_token_here"
python main.py
```

---

## 🔒 Note

* Replace `your_token_here` with your actual Hugging Face API token.
* Never expose your token in public repositories.
