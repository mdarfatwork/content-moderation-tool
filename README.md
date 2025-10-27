# 🛡️ AI Content Moderation & Text Summarization Tool

A simple Python tool to analyze any text for **toxicity** and generate a **concise AI-powered summary**.

The tool uses free, open-source AI models from Hugging Face.

---

## 🚀 Features

### 1. Toxicity Analysis

Detects if a text contains toxic content using the `unitary/toxic-bert` model.

Categories include:

- Toxic
- Severe Toxic
- Obscene
- Threat
- Insult
- Identity Hate

### 2. Text Summarization

Generates a concise summary of the input text using the `t5-small` model.

---

## 📦 Installation

### 1️⃣ Clone the repository

```bash
git clone https://github.com/mdarfatwork/content-moderation-tool.git
cd content-moderation-tool
```

### 2️⃣ Create a virtual environment

```bash
python -m venv venv
```

### 3️⃣ Activate the virtual environment

**Windows:**

```bash
venv\Scripts\activate
```

**macOS / Linux:**

```bash
source venv/bin/activate
```

### 4️⃣ Install dependencies

```bash
pip install -r requirements.txt
```

---

## 📋 Requirements

```
torch==2.4.1
transformers==4.45.2
numpy==1.26.4
```

---

## ▶️ Usage

Run the script:

```bash
python main.py
```

Paste or type the text you want to analyze and press Enter.

The output will display:

- Toxicity scores for all categories
- AI-generated summary of the text

---

## 💡 Example

### Input

```
Artificial Intelligence (AI) is a branch of computer science that aims to create machines capable of intelligent behavior. 
It has applications in healthcare, finance, education, and many other fields.
```

### Output

```
--- Toxicity Analysis ---
toxic: 0.00
severe_toxic: 0.00
obscene: 0.00
threat: 0.00
insult: 0.00
identity_hate: 0.00

--- Text Summary ---
AI is a branch of computer science that creates machines capable of intelligent behavior with applications in various fields.
```

---

## ⚠️ Notes

- For longer texts, the summary may truncate to fit the model's token limit.
- The tool uses small models (t5-small) to balance speed and accuracy.

---

## 📁 File Structure

```
content-moderation-tool/
│
├── main.py              # Main script
├── requirements.txt     # Python dependencies
└── README.md            # Project documentation
```

---

## 📜 License

MIT License

---

## 🙏 Acknowledgements

- [Hugging Face Transformers](https://huggingface.co/docs/transformers/)
- [unitary/toxic-bert](https://huggingface.co/unitary/toxic-bert)
- [t5-small](https://huggingface.co/google-t5/t5-small)

---

## 🧑💻 Author

**Momin Mohammed Arfat**  
Full Stack / Python Developer  
⭐ GitHub: [@mdarfatwork](https://github.com/mdarfatwork)