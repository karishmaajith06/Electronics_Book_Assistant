⚡ Electronics Book Assistant

AI-Powered Electronics Learning and Question Answering System

📌 Project Overview

Electronics Book Assistant is an intelligent learning application designed to help students understand electronics concepts using digital textbooks in PDF format.

The application processes electronics reference materials, extracts relevant information, and helps users find answers to their questions through an interactive search interface.

It also provides an integrated electronics calculator to perform mathematical and basic electrical calculations.

🎯 Project Objectives

- Simplify the process of learning electronics concepts.
- Provide quick access to information from electronics textbooks.
- Extract and organize information from multiple PDF documents.
- Implement semantic and keyword-based document retrieval.
- Perform basic electrical and mathematical calculations.

✨ Key Features

- PDF Processing: Extracts text from multiple electronics PDF books.
- Text Embeddings: Converts extracted text into numerical representations.
- Vector Database: Stores document embeddings using ChromaDB.
- Hybrid Search: Combines semantic vector search and BM25 keyword search.
- Electronics Calculator: Performs mathematical and electrical calculations.
- Ohm's Law Calculator: Calculates voltage, current, and resistance.
- Electrical Power Calculator: Calculates electrical power.
- Interactive Interface: Provides a user-friendly interface using Streamlit.

🛠️ Technologies Used

Technology| Purpose
Python 3.12| Core programming language
Streamlit| Web application interface
PyMuPDF| PDF text extraction
Sentence Transformers| Text embedding generation
ChromaDB| Vector database
Rank-BM25| Keyword-based search
SymPy| Mathematical calculations
NumPy| Numerical operations
Pandas| Data processing

📂 Project Structure

Electronics_Book_Assistant/
│
├── books/
│   ├── Electronics reference pack.pdf
│   ├── Fiore DC electrical circuit analysis.pdf
│   └── Fiore semiconductor device.pdf
│
├── data/
├── venv/
│
├── app.py
├── pdf_processor.py
├── embeddings.py
├── hybrid_search.py
├── calculator.py
├── requirements.txt
└── README.md

⚙️ Installation and Setup

1. Clone the Repository

git clone YOUR_GITHUB_REPOSITORY_URL

2. Navigate to the Project Folder

cd Electronics_Book_Assistant

3. Create a Virtual Environment

python -m venv venv

4. Activate the Virtual Environment

For Windows:

venv\Scripts\activate

5. Install Required Libraries

pip install -r requirements.txt

▶️ Run the Application

Start the Streamlit application using:

streamlit run app.py

The application will open in your default web browser.

📚 Supported Learning Materials

The application uses electronics reference PDFs, including:

- Electronics Reference Pack
- DC Electrical Circuit Analysis
- Semiconductor Devices

Additional PDF materials can be added to the "books" folder.

🔍 Search Methodology

The application uses a hybrid information retrieval approach:

1. Extract text from PDF documents.
2. Divide the extracted text into smaller chunks.
3. Generate embeddings using Sentence Transformers.
4. Store embeddings in ChromaDB.
5. Perform semantic vector search.
6. Perform keyword-based BM25 search.
7. Combine and rank the retrieved results.

🧮 Calculation Capabilities

The integrated calculator supports:

- Mathematical expression evaluation.
- Ohm's Law calculations.
- Electrical power calculations.

🚀 Future Enhancements

- AI-generated answers with contextual explanations.
- Conversational chatbot functionality.
- Chat history and conversation management.
- Improved document citations and page references.
- Support for additional electronics textbooks.
- Enhanced user interface and accessibility.

🎓 Project Purpose

This project aims to develop a practical electronics learning assistant that combines document processing, intelligent information retrieval, and electrical calculations in one application.

👩‍💻 Developer

Name: Karishma A

Project: Electronics Book Assistant

Domain: Artificial Intelligence and Electronics

Technologies: Python, Streamlit, ChromaDB, Sentence Transformers