# AI Fundamentals Learning Plan - September 2023

## Focus Areas
1. AI-102 Certification Preparation
2. Python Programming Fundamentals
3. Essential Mathematics for AI
4. System Design Basics

## Project Structure
```
.
├── README.md
├── requirements.txt
├── setup.py
├── notebooks/
│   ├── python_basics/
│   ├── math_exercises/
│   └── ai_102_prep/
├── system_design/
└── practice/
    ├── mini_ai_tasks/
    └── math_implementations/
```

## Learning Path

### AI-102 Preparation
- Plan and manage AI solutions
- Implement AI workloads
- Azure AI Services integration

### Python Fundamentals
- Variables and Data Types
- Control Flow and Functions
- Data Structures
- NumPy Basics

### Mathematics Essentials
- Vectors and Matrices
- Linear Transformations
- Basic Statistics
- Embeddings Concepts

### System Design
- Basic AI Architecture Patterns
- Integration Patterns
- Scalability Concepts

## Weekly Breakdown

### Week 1: Vectors Basics
- **Topics**
  - Scalars, vectors, vector operations
  - Dot product and magnitude
  - Cosine similarity
  - Embeddings introduction
- **Hands-on Tasks**
  - 2D/3D vector operations with NumPy
  - Custom dot product implementation
  - Cosine similarity function
  - Vector visualization
- **Deliverable**: `notebooks/math_exercises/01_vector_operations.ipynb`

### Week 2: Matrices Basics
- **Topics**
  - Matrix operations (addition, multiplication)
  - Matrix properties (identity, transpose, inverse)
  - Linear transformations
- **Hands-on Tasks**
  - Matrix multiplication implementation
  - Inverse matrix computation
  - 2D transformations visualization
- **Deliverable**: `notebooks/math_exercises/02_matrix_operations.ipynb`

### Week 3: Embeddings Introduction
- **Topics**
  - Text/image embeddings concept
  - Similarity metrics in high dimensions
  - Nearest neighbor search basics
- **Hands-on Tasks**
  - 5D vector similarity computation
  - Sentence embeddings generation
  - Similarity comparison
- **Deliverable**: `notebooks/math_exercises/03_embeddings_intro.ipynb`

### Week 4: Mini Project
- **Project**: Text Similarity Search Demo
- **Components**
  - Sentence-transformers implementation
  - Dataset creation and embedding
  - Similarity search engine
  - PCA visualization
- **Deliverable**: `practice/mini_ai_tasks/text_similarity_project.ipynb`

## Installation & Setup

### Quick Start
```bash
# Clone repository
git clone <repository-url>
cd Python + Maths

# Run setup script
python setup.py

# Activate virtual environment
source venv/bin/activate  # Unix/macOS
venv\Scripts\activate     # Windows
```

See [INSTALL.md](INSTALL.md) for detailed setup instructions and troubleshooting.

## Getting Started
1. Install dependencies: `pip install -r requirements.txt`
2. Start with python_basics notebooks
3. Complete daily exercises in practice/

### Practice Projects
Located in `practice/` directory:

#### Mini AI Tasks
- Text classification using Azure AI
- Image recognition basics
- Sentiment analysis implementation
- Language detection sample

#### Math Implementations
- Vector operations
- Matrix multiplication
- Basic statistics calculator
- Embedding visualization
