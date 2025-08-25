# 🌱 User Manual — ETL3 Project

This project demonstrates a **complete ETL (Extract → Transform → Load) pipeline** using **Python, PySpark, and PostgreSQL**, with a **Streamlit web app** for simple visualization.

You don’t need to be technical — just follow the steps below in order.

---

## 📦 1. What You Will Need

Before starting, install the following on your computer (Linux / Ubuntu recommended):

1. **Python 3.11+**  
   Check with:  
   ```bash
   python3 --version
   ```
   If not installed:  
   ```bash
   sudo apt update && sudo apt install python3 python3-venv python3-pip -y
   ```

2. **Java (OpenJDK 11 or higher)**  
   Needed for PySpark.  
   ```bash
   sudo apt install openjdk-11-jdk -y
   ```

3. **PostgreSQL database**  
   ```bash
   sudo apt install postgresql postgresql-contrib -y
   ```

   After installation, set a password for the default database user:
   ```bash
   sudo -i -u postgres psql
   ALTER USER postgres WITH PASSWORD 'password123';
   \q
   ```

4. **Git** (to download the project)  
   ```bash
   sudo apt install git -y
   ```

---

## 📥 2. Download the Project

Open a terminal and run:

```bash
git clone https://github.com/TisaManandhar/ETL3.git
cd ETL3
```

👉 If you got a **ZIP file instead**, simply unzip it and go into the folder:
```bash
unzip ETL3_project_with_data.zip
cd ETL3
```

---

## 🛠 3. Setup the Project

1. Create a Python virtual environment:
   ```bash
   python3 -m venv venv
   source venv/bin/activate
   ```

2. Install required packages:
   ```bash
   pip install -r requirements.txt
   ```

3. Copy the sample environment file:
   ```bash
   cp .env.example .env
   ```

   This tells the project how to connect to your PostgreSQL database.  
   Default values are:
   ```
   PG_USER=postgres
   PG_PASSWORD=password123
   PG_DATABASE=postgres
   PG_HOST=localhost
   PG_PORT=5432
   ```

---

## 📂 4. Check the Dataset

A sample dataset (`Biomes.csv`) is already included in the `output/` folder:

```
Biome,Continent,Area_km2,Climate
Tropical Rainforest,South America,5500000,Humid
Savanna,Africa,13000000,Dry/Wet
Desert,Africa,9300000,Arid
Temperate Forest,Europe,7400000,Temperate
Taiga,Asia,17000000,Cold
Tundra,Arctic,11000000,Polar
```

You can replace this file with your own dataset (just keep it as a CSV).

---

## 🚀 5. Run the ETL Pipeline

From inside the project folder, run:

```bash
./run_pipeline.sh
```

This will:
1. **Extract** → Copy the CSV file into the project  
2. **Transform** → Clean and save data into Parquet format using PySpark  
3. **Load** → Insert the cleaned data into PostgreSQL table `biomes`

---

## ✅ 6. Verify Data in PostgreSQL

Check if rows were inserted:

```bash
psql -U postgres -h localhost -d postgres -c "SELECT * FROM biomes LIMIT 5;"
```

You should see some sample data.

---

## 📊 7. Run the Web App

Start the Streamlit app:

```bash
streamlit run app/streamlit_app.py
```

It will show a link like:

```
Local URL: http://localhost:8501
```

👉 Open that in your browser.

You’ll see:
- A title: **Biomes Explorer**
- A data table with all the loaded biomes

---

## 🔧 8. Common Issues & Fixes

- **Password authentication failed for user postgres**  
  → Make sure you set the password (`password123`) correctly in PostgreSQL.  
  ```bash
  sudo -i -u postgres psql
  ALTER USER postgres WITH PASSWORD 'password123';
  \q
  ```

- **Java gateway error in PySpark**  
  → Ensure Java is installed:  
  ```bash
  java -version
  ```

- **Table not found in Streamlit app**  
  → Run the ETL pipeline again:  
  ```bash
  ./run_pipeline.sh
  ```

---

## 🎯 9. Project Summary

- **Extract**: Copy raw CSV into project folder  
- **Transform**: Clean and convert to Parquet using PySpark  
- **Load**: Save into PostgreSQL  
- **Visualize**: Streamlit web app for browsing data  

This completes a **full ETL pipeline** with both backend (database) and frontend (web app) parts.

---

✨ Congratulations! You now have a working ETL pipeline and dashboard app.
