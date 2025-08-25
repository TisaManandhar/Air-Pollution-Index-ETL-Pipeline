# ETL3 Project

This project demonstrates a simple **ETL pipeline** using Python, PySpark, and PostgreSQL,
with a **Streamlit** web app for visualization.

## Steps to Run

### 1. Install prerequisites
- Python 3, pip, virtualenv
- Java (OpenJDK 11+)
- PostgreSQL (set password to `password123`)

### 2. Setup project
```bash
git clone <this-repo>
cd ETL3
python3 -m venv venv
source venv/bin/activate
pip install -r requirements.txt
cp .env.example .env
```

### 3. Add dataset
Place your `Biomes.csv` in the `output/` folder.

### 4. Run ETL
```bash
./run_pipeline.sh
```

### 5. Run web app
```bash
streamlit run app/streamlit_app.py
```
Then open [http://localhost:8501](http://localhost:8501).

---
