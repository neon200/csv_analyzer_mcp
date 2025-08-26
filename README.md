# 📊 CSV Chart Generator Using MCP

A powerful Python application that automatically analyzes CSV files and generates intelligent charts using MCP (Model Context Protocol) and Streamlit. The application leverages Groq's LLM to suggest optimal chart types and automatically creates visualizations for your data.

## ✨ Features

- **Automatic Chart Generation**: Intelligently creates multiple chart types based on your data
- **Smart Column Detection**: Automatically identifies numeric and categorical columns
- **Multiple Chart Types**: Supports histograms, bar charts, pie charts, box plots, and scatter plots
- **Interactive Web Interface**: Easy-to-use Streamlit interface for file upload and chart viewing
- **AI-Powered Suggestions**: Uses Groq's Llama model for intelligent chart type recommendations
- **Export Functionality**: Download individual charts as PNG files
- **Data Overview**: Provides summary statistics about your dataset

## 🛠️ Technology Stack

- **Backend**: Python with MCP (Model Context Protocol)
- **Frontend**: Streamlit
- **Data Processing**: Pandas
- **Visualization**: Matplotlib, Seaborn
- **AI Integration**: Groq API with Llama-3.3-70b-versatile
- **File Handling**: Base64 encoding for chart images

## 📋 Requirements

```txt
streamlit
pandas
matplotlib
seaborn
fastmcp
groq
asyncio
```

## 🚀 Installation

1. **Clone the repository** (or save the files locally):
   ```bash
   git clone <repository-url>
   cd csv-chart-generator
   ```

2. **Install dependencies**:
   ```bash
   pip install streamlit pandas matplotlib seaborn fastmcp groq
   ```

3. **Set up Groq API Key**:
   - Get your API key from [Groq Console](https://console.groq.com/)
   - Update the `GROQ_API_KEY` in `mcp_csv_analyzer.py` with your key
   - Or set it as an environment variable:
     ```bash
     export GROQ_API_KEY="your_api_key_here"
     ```

## 🎯 Usage

### Running the Streamlit App

1. **Start the application**:
   ```bash
   streamlit run streamlit_app.py
   ```

2. **Open your browser** to the provided URL (typically `http://localhost:8501`)

3. **Upload your CSV file** using the file uploader

4. **Click "🚀 Generate Charts"** to automatically create visualizations

5. **View and download** the generated charts

### Running the MCP Server Standalone

```bash
python mcp_csv_analyzer.py
```

## 📊 Supported Chart Types

| Chart Type | Best For | Column Requirements |
|------------|----------|-------------------|
| **Histogram** | Distribution of numeric data | 1 numeric column |
| **Bar Chart** | Categorical data frequency | 1 categorical column |
| **Pie Chart** | Categorical proportions | 1 categorical column (≤8 categories) |
| **Box Plot** | Data distribution and outliers | 1 numeric column |
| **Scatter Plot** | Relationship between variables | 2 numeric columns |

## 🔧 Configuration

### Chart Generation Limits
- Maximum 20 charts per analysis
- Up to 5 numeric columns for histograms/box plots
- Up to 10 categorical columns for bar/pie charts
- Maximum 3 scatter plots
- Categorical columns limited to 2-500 unique values

### Customization Options
You can modify the following in `mcp_csv_analyzer.py`:
- Chart figure size: `plt.figure(figsize=(10, 6))`
- DPI for image export: `dpi=150`
- Sample size for scatter plots: `min(1000, len(df))`
- Maximum categories for pie charts: `.head(8)`

## 📁 File Structure

```
csv-chart-generator/
├── mcp_csv_analyzer.py    # MCP server with chart generation logic
├── streamlit_app.py       # Streamlit web interface
└── README.md             # This file
```

## 🔍 How It Works

1. **File Upload**: CSV file is uploaded through Streamlit interface
2. **Data Analysis**: Pandas loads and analyzes the dataset structure
3. **Column Classification**: Automatically identifies numeric and categorical columns
4. **AI Suggestions**: Groq API suggests optimal chart types (with fallback)
5. **Chart Generation**: Matplotlib creates charts based on data types
6. **Image Encoding**: Charts converted to base64 for web display
7. **Interactive Display**: Charts shown in Streamlit with download options

## 🚨 Error Handling

The application includes robust error handling for:
- Invalid CSV files
- Missing or corrupt data
- API connection issues
- Unsupported data types
- Memory limitations

## 🔒 Security Notes

- The Groq API key is currently hardcoded (update for production use)
- Temporary files are automatically cleaned up
- No persistent data storage
- File uploads are processed in memory


## 🐛 Troubleshooting

### Common Issues

**Charts not generating:**
- Check if CSV has numeric/categorical columns
- Verify Groq API key is valid
- Ensure data isn't empty or corrupted

**Memory errors:**
- Try smaller CSV files (<50MB recommended)
- Reduce the number of chart types generated

**API errors:**
- Verify internet connection
- Check Groq API key and quotas
- The app will use fallback chart suggestions if API fails

