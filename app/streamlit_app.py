import os, pandas as pd, streamlit as st, psycopg2
from psycopg2.extras import RealDictCursor
from dotenv import load_dotenv

load_dotenv()
st.set_page_config(page_title="Biomes Explorer", layout="wide")
st.title("🌱 Biomes Explorer")

PG_USER=os.getenv("PG_USER","postgres")
PG_PASSWORD=os.getenv("PG_PASSWORD","password123")
PG_DB=os.getenv("PG_DATABASE","postgres")
PG_HOST=os.getenv("PG_HOST","localhost")
PG_PORT=int(os.getenv("PG_PORT","5432"))

@st.cache_data(show_spinner=False)
def load_data():
    conn = psycopg2.connect(dbname=PG_DB, user=PG_USER, password=PG_PASSWORD, host=PG_HOST, port=PG_PORT)
    try:
        with conn.cursor(cursor_factory=RealDictCursor) as cur:
            cur.execute("SELECT * FROM biomes LIMIT 5000;")
            return pd.DataFrame(cur.fetchall())
    finally:
        conn.close()

df = load_data()
if df.empty:
    st.info("No data found in 'biomes'. Run the ETL first.")
else:
    st.success(f"Loaded {len(df)} rows.")
    st.dataframe(df, use_container_width=True)
