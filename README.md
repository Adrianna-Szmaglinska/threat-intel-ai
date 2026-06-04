# Threat Intelligence AI Platform

An AI-powered threat intelligence enrichment platform that combines Indicator of Compromise (IOC) analysis, multi-source enrichment, risk scoring, and AI-generated threat assessments to provide comprehensive security intelligence.

## 🎯 Features

- **IOC Enrichment**: Query multiple threat intelligence sources (VirusTotal, AbuseIPDB)
- **Risk Scoring**: Automated risk calculation and classification
- **AI Threat Assessment**: Leverage LLMs (Llama 3.2) for intelligent threat analysis
- **MITRE ATT&CK Mapping**: Identify potential attack techniques
- **Executive Reporting**: Generate downloadable threat reports
- **Interactive Visualization**: Visual threat indicator analysis with Plotly
- **Web Interface**: User-friendly Streamlit dashboard

## 📋 Requirements

- Python 3.8+
- API Keys:
  - VirusTotal API key
  - AbuseIPDB API key
- Ollama (for local LLM inference with Llama 3.2)

## 🚀 Getting Started

### 1. Clone the Repository

```bash
git clone <repository-url>
cd threat-intel-ai
```

### 2. Create Virtual Environment

```bash
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate
```

### 3. Install Dependencies

```bash
pip install -r requirements.txt
```

### 4. Configure Environment Variables

Create a `.env` file in the project root:

```env
VT_API_KEY=your_virustotal_api_key
ABUSEIPDB_API_KEY=your_abuseipdb_api_key
```

Get your API keys from:
- **VirusTotal**: https://www.virustotal.com/gui/home/upload
- **AbuseIPDB**: https://www.abuseipdb.com/register

### 5. Set Up Ollama

Install Ollama and pull the Llama 3.2 model:

```bash
ollama pull llama3.2
```

Start the Ollama service:

```bash
ollama serve
```

### 6. Run the Application

```bash
streamlit run app.py
```

The application will open at `http://localhost:8501`

## 📁 Project Structure

```
threat-intel-ai/
├── app.py                 # Main Streamlit application
├── agent.py              # LLM-based threat analysis agent
├── tools.py              # External API integration tools
├── mitre_mapper.py       # MITRE ATT&CK mapping utilities
├── risk_scoring.py       # Risk calculation and classification
├── utils/
│   ├── helpers.py        # Utility functions (IP validation, etc.)
│   └── __pycache__/
├── requirements.txt      # Python dependencies
├── .env                  # Environment variables (not in repo)
├── LICENSE               # MIT License
└── README.md             # This file
```

## 🔧 Core Components

### app.py
Main Streamlit application providing the web interface for:
- IOC input and analysis
- Risk overview metrics
- Threat intelligence summaries
- Visualization of threat indicators
- Raw API response inspection
- Report generation and export

### agent.py
LLM-powered threat analysis using LangChain and Ollama:
- Analyzes enriched IOC data
- Generates threat assessments
- Provides recommended actions
- Identifies likely ATT&CK techniques

### tools.py
External threat intelligence API integrations:
- **VirusTotal**: File and URL reputation data
- **AbuseIPDB**: IP reputation and abuse reports

### risk_scoring.py
Risk quantification engine:
- Calculates composite risk scores from multiple signals
- Classifies risk levels (Low, Medium, High)
- Formula: `(malicious × 10) + (suspicious × 5) + (abuse_score × 0.5)`

### utils/helpers.py
Utility functions:
- IP address validation
- Data formatting and normalization

## 📊 Risk Classification

| Score Range | Risk Level | Action |
|-------------|-----------|--------|
| 0-39       | Low       | Monitor |
| 40-74      | Medium    | Investigate |
| 75-100     | High      | Block/Alert |

## 🔄 Analysis Workflow

1. **Input**: User enters an IP address
2. **Validation**: IP format is validated
3. **Enrichment**: 
   - VirusTotal lookup executes
   - AbuseIPDB lookup executes
4. **Risk Scoring**: Composite risk score is calculated
5. **AI Analysis**: LLM generates threat assessment using enriched data
6. **Presentation**:
   - Risk metrics displayed
   - Threat indicators visualized
   - MITRE ATT&CK techniques mapped
   - Full report generated
7. **Export**: User downloads threat report

## 🛠️ Dependencies

| Package | Purpose |
|---------|---------|
| streamlit | Web framework |
| requests | HTTP client for APIs |
| python-dotenv | Environment variable management |
| langchain | LLM framework |
| langchain-core | Core LangChain utilities |
| langchain-community | Community integrations |
| langchain-ollama | Ollama LLM integration |
| pandas | Data manipulation |
| plotly | Interactive visualization |

## 📝 Usage Example

```
1. Start the Streamlit app: streamlit run app.py
2. Enter an IP address (e.g., 8.8.8.8)
3. Click "Analyze IOC"
4. Review:
   - Risk score and classification
   - VirusTotal reputation data
   - AbuseIPDB abuse reports
   - AI-generated threat assessment
   - MITRE ATT&CK technique mapping
5. Download threat report in text format
```

## ⚙️ Configuration

### API Rate Limits

Be aware of API rate limits:
- **VirusTotal**: Check your plan limits at https://www.virustotal.com/gui/my-apikey
- **AbuseIPDB**: Check your plan limits at https://www.abuseipdb.com/account/api

### Ollama Models

To use a different LLM model, edit `agent.py`:

```python
llm = ChatOllama(
    model="your_model_name"  # Change this
)
```

Available models: https://ollama.ai/library

## 🔐 Security Considerations

- **Never commit `.env` file** containing API keys to version control
- Use environment variables for all sensitive credentials
- Implement API rate limiting in production
- Validate all user input (IP addresses, etc.)
- Consider implementing authentication for web interface
- Audit all IOC lookups for compliance requirements

## 🤝 Contributing

Contributions are welcome! Please feel free to submit pull requests or open issues for bugs and feature requests.

## 📄 License

This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details.

## 🆘 Troubleshooting

### Connection Issues with Ollama
- Ensure Ollama service is running: `ollama serve`
- Check Ollama is accessible at `http://localhost:11434`
- Verify model is downloaded: `ollama list`

### API Key Errors
- Verify `.env` file is in the project root
- Check API keys are correct and not expired
- Ensure API keys have appropriate permissions

### Import Errors
- Verify all dependencies are installed: `pip install -r requirements.txt`
- Confirm virtual environment is activated

## 📚 Resources

- [Streamlit Documentation](https://docs.streamlit.io/)
- [LangChain Documentation](https://python.langchain.com/)
- [VirusTotal API](https://developers.virustotal.com/reference/)
- [AbuseIPDB API](https://docs.abuseipdb.com/)
- [Ollama Documentation](https://ollama.ai/)
- [MITRE ATT&CK Framework](https://attack.mitre.org/)

## 👤 Author

Created as an AI-powered threat intelligence solution.

---

**Last Updated**: 2026-06-04
