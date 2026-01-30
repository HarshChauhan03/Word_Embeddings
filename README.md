# 🧠 Word Embeddings using Word2Vec | Advanced NLP

![Python](https://img.shields.io/badge/Python-3.x-blue)
![NLP](https://img.shields.io/badge/Field-NLP-green)
![Model](https://img.shields.io/badge/Model-Word2Vec-orange)
![Status](https://img.shields.io/badge/Status-Completed-brightgreen)

This project demonstrates **Word Embeddings**, a key concept in modern Natural Language Processing (NLP), where words are represented as dense numerical vectors that capture meaning and relationships between words.

This project marks the transition from **basic NLP techniques (BoW, TF-IDF)** to **Deep Learning–based NLP**.

---

## 📌 What are Word Embeddings?

Traditional NLP approaches treat words as numbers or frequencies.  
Word embeddings represent words as **vectors in multi-dimensional space**, allowing machines to understand semantic meaning.

### Key Idea:
- Words with similar meanings have similar vectors  
- Relationships between words can be captured mathematically  

**Example:**
king − man + woman ≈ queen


---

## 🎯 Project Objective

This project aims to:

✅ Train a Word2Vec model on sample text  
✅ Convert words into vector representations  
✅ Find similar words based on meaning  
✅ Measure similarity between words using cosine similarity  

---

## 🧠 How Word2Vec Works

Word2Vec is a shallow neural network model that learns word representations based on context.

It has two architectures:
- **CBOW (Continuous Bag of Words)** — Predicts a word from surrounding words  
- **Skip-gram** — Predicts surrounding words from a target word  

This implementation uses **Word2Vec via the Gensim library**.

---

## 📂 Project Structure


```bash
Day08_Word_Embeddings/
├── word_embeddings.py
└── README.md
```

---

## ⚙️ Technologies Used

- Python 🐍  
- Gensim (Word2Vec implementation)  
- NumPy  
- Scikit-learn  

---

## ▶️ How to Run

### Step 1 — Install dependencies
```bash
pip install gensim scikit-learn numpy
```

### Step 2 — Run the script
```bash
python word_embeddings.py
```
✅ Output You Will See

```bash
Vector representation of a word
List of words similar to a target word
Cosine similarity score between words
```

### 🚀 Learning Outcomes

By completing this project, you will:

✔ Understand word embeddings
✔ Learn how machines capture word meaning
✔ Use Word2Vec model
✔ Compute semantic similarity between words
✔ Move from traditional NLP to modern NLP

### 📖 Why This Matters

Word embeddings are used in:

Chatbots 🤖

Search engines 🔍

Recommendation systems 🎯

Sentiment analysis

Machine translation

They form the foundation for advanced models like BERT, GPT, and Transformers.

### 👨‍💻 Author

Harsh Chauhan
Computer Engineering Student
Interested in AI, NLP & Data Science

⭐ If you found this project helpful, consider giving it a star!
