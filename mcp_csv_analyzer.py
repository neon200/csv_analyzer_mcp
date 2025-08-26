import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
import io
import base64
from mcp.server.fastmcp import FastMCP
from groq import Groq
import asyncio

mcp = FastMCP("CSV Chart Analyzer")
GROQ_API_KEY="your_api_key_here"
groq_client = Groq(api_key=GROQ_API_KEY)

def create_chart(df, chart_type, cols, title):
    """Simple chart creator"""
    plt.figure(figsize=(10, 6))
    
    if chart_type == "histogram" and len(cols) == 1:
        plt.hist(df[cols[0]].dropna(), bins=30, alpha=0.7)
        plt.title(f'Histogram - {cols[0]}')
    elif chart_type == "bar" and len(cols) == 1:
        counts = df[cols[0]].value_counts().head(15)
        plt.bar(range(len(counts)), counts.values)
        plt.xticks(range(len(counts)), counts.index, rotation=45)
        plt.title(f'Bar Chart - {cols[0]}')
    elif chart_type == "pie" and len(cols) == 1:
        counts = df[cols[0]].value_counts().head(8)
        plt.pie(counts.values, labels=counts.index, autopct='%1.1f%%')
        plt.title(f'Pie Chart - {cols[0]}')
    elif chart_type == "box" and len(cols) == 1:
        plt.boxplot(df[cols[0]].dropna())
        plt.title(f'Box Plot - {cols[0]}')
    elif chart_type == "scatter" and len(cols) == 2:
        sample = df.sample(min(1000, len(df)))
        plt.scatter(sample[cols[0]], sample[cols[1]], alpha=0.6)
        plt.xlabel(cols[0])
        plt.ylabel(cols[1])
        plt.title(f'Scatter - {cols[1]} vs {cols[0]}')
    else:
        plt.close()
        return ""
    
    plt.tight_layout()
    buffer = io.BytesIO()
    plt.savefig(buffer, format='png', dpi=150, bbox_inches='tight')
    buffer.seek(0)
    image_base64 = base64.b64encode(buffer.getvalue()).decode()
    plt.close()
    return image_base64

@mcp.tool()
async def analyze_csv_and_generate_charts(csv_file_path: str):
    """Simple CSV analyzer"""
    try:
        df = pd.read_csv(csv_file_path)
        charts = {}
        count = 0
        
        # Get suggestions from Groq
        try:
            response = groq_client.chat.completions.create(
                model="llama-3.3-70b-versatile",
                messages=[{"role": "user", "content": "Suggest 5 chart types from: histogram, bar, pie, box, scatter. Respond with JSON array."}],
                temperature=0.3, max_tokens=100
            )
            suggestions = ["histogram", "bar", "pie", "box", "scatter"]  # fallback
        except:
            suggestions = ["histogram", "bar", "pie", "box", "scatter"]
        
        # Find chartable columns
        numeric_cols = [col for col in df.columns if pd.api.types.is_numeric_dtype(df[col])]
        categorical_cols = [col for col in df.columns if df[col].dtype == 'object' and 2 <= df[col].nunique() <= 500]
        
        # Generate charts
        for col in numeric_cols[:5]:  # Max 5 numeric
            for chart_type in ["histogram", "box"]:
                if count < 20:
                    img = create_chart(df, chart_type, [col], f'{chart_type} - {col}')
                    if img:
                        charts[f"{chart_type}_{count}"] = {
                            'image': img, 'title': f'{chart_type.title()} - {col}', 'columns': (col,)
                        }
                        count += 1
        
        for col in categorical_cols[:10]:  # Max 10 categorical
            for chart_type in ["bar", "pie"]:
                if count < 20:
                    img = create_chart(df, chart_type, [col], f'{chart_type} - {col}')
                    if img:
                        charts[f"{chart_type}_{count}"] = {
                            'image': img, 'title': f'{chart_type.title()} - {col}', 'columns': (col,)
                        }
                        count += 1
        
        # Scatter plots
        if len(numeric_cols) >= 2:
            for i in range(min(3, len(numeric_cols)-1)):
                if count < 20:
                    img = create_chart(df, "scatter", [numeric_cols[i], numeric_cols[i+1]], "scatter")
                    if img:
                        charts[f"scatter_{count}"] = {
                            'image': img, 'title': f'Scatter - {numeric_cols[i+1]} vs {numeric_cols[i]}', 
                            'columns': (numeric_cols[i], numeric_cols[i+1])
                        }
                        count += 1
        
        return {
            "status": "success",
            "file_info": {"rows": len(df), "columns": len(df.columns), 
                         "numeric_columns": len(numeric_cols), "categorical_columns": len(categorical_cols)},
            "chart_suggestions": suggestions,
            "generated_charts": charts,
            "total_charts_generated": len(charts)
        }
    except Exception as e:
        return {"status": "error", "error_message": str(e)}

if __name__ == "__main__":
    mcp.run()
