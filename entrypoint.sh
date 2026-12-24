#!/bin/bash
set -e

# Step 0: Build the combined MindMate-v1 dataset
# (fuses MentalChat16K + mental-health conversations + go_emotions;
#  automatically skipped if the dataset file already exists)
python scripts/build_dataset.py --output-dir ai_engine/data

# Step 1: Build vector store from MindMate-v1
python ai_engine/vector_store.py

# Step 2: Sanity-check the RAG pipeline.
python ai_engine/rag_pipeline.py

# Step 3: Start the Streamlit app
streamlit run ai_engine/app.py --server.port 8501 --server.address 127.0.0.1
