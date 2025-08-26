import streamlit as st
import asyncio
import pandas as pd
import base64
import tempfile
import os
from mcp_csv_analyzer import analyze_csv_and_generate_charts

st.title("📊 CSV Chart Generator")
uploaded_file = st.file_uploader("Upload CSV", type="csv")

if uploaded_file:
    with tempfile.NamedTemporaryFile(mode="wb", suffix=".csv", delete=False) as tmp_file:
        tmp_file.write(uploaded_file.getvalue())
        tmp_file_path = tmp_file.name
    
    try:
        df = pd.read_csv(tmp_file_path)
        st.success(f"✅ Loaded: {len(df)} rows, {len(df.columns)} columns")
        
        if st.button("🚀 Generate Charts"):
            with st.spinner("Generating charts..."):
                result = asyncio.run(analyze_csv_and_generate_charts(tmp_file_path))
            
            if result["status"] == "success":
                st.metric("Generated Charts", result["total_charts_generated"])
                
                for chart_name, chart_info in result["generated_charts"].items():
                    st.subheader(chart_info['title'])
                    st.image(f"data:image/png;base64,{chart_info['image']}", use_container_width=True)
                    st.download_button(
                        "Download", 
                        base64.b64decode(chart_info['image']),
                        f"{chart_name}.png", 
                        key=chart_name
                    )
            else:
                st.error(f"Error: {result['error_message']}")
    except Exception as e:
        st.error(f"Error: {e}")
    finally:
        os.unlink(tmp_file_path)
