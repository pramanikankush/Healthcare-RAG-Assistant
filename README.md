# Healthcare RAG Assistant 🏥

A sophisticated healthcare information system powered by Retrieval-Augmented Generation (RAG) technology, providing evidence-based medical information from trusted sources.

## 🌟 Features

- **Intelligent Query Processing**: Advanced RAG system using Google's Gemini 1.5 Flash model
- **Trusted Medical Sources**: Information from WHO, CDC, Mayo Clinic, NHS, and other authoritative sources
- **Interactive Dashboard**: Modern, responsive web interface with smooth animations
- **Quick Suggestions**: Pre-built health queries for instant access
- **Health Tips**: Daily wellness recommendations
- **Chat History**: Session-based query history with timestamps
- **Source Attribution**: All responses include verified medical sources
- **Real-time Processing**: Fast response times with processing metrics

## 🚀 Quick Start

### Prerequisites

- Python 3.8+
- Google API Key (for Gemini model)

### Installation

1. **Clone the repository**
   ```bash
   git clone <repository-url>
   cd healthcare_rag
   ```

2. **Create virtual environment**
   ```bash
   python -m venv venv
   source venv/bin/activate  # On Windows: venv\Scripts\activate
   ```

3. **Install dependencies**
   ```bash
   pip install -r requirements.txt
   ```

4. **Set up environment variables**
   ```bash
   # Create .env file
   echo "GOOGLE_API_KEY=your_google_api_key_here" > .env
   echo "SECRET_KEY=your_secret_key_here" >> .env
   ```

5. **Run the application**
   ```bash
   python app.py
   ```

6. **Access the application**
   Open your browser and navigate to `http://127.0.0.1:5000`

## 🔧 Configuration

### Environment Variables

| Variable | Description | Required |
|----------|-------------|----------|
| `GOOGLE_API_KEY` | Google Gemini API key | Yes |
| `SECRET_KEY` | Flask session secret key | No (auto-generated) |
| `USER_AGENT` | Custom user agent for requests | No (auto-set) |

### Medical Data Sources

The system automatically loads data from these trusted sources:
- World Health Organization (WHO)
- Centers for Disease Control and Prevention (CDC)
- Mayo Clinic
- National Health Service (NHS)
- WebMD
- Healthline
- MedlinePlus
- Johns Hopkins Medicine
- Cleveland Clinic
- National Institutes of Health (NIH)

## 📁 Project Structure

```
healthcare_rag/
├── app.py                 # Main Flask application
├── templates/
│   └── index.html        # Frontend interface
├── static/               # Static assets (if any)
├── requirements.txt      # Python dependencies
├── .env                 # Environment variables
├── .flaskenv           # Flask configuration
├── .gitignore          # Git ignore rules
└── README.md           # Project documentation
```

## 🛠️ Technology Stack

- **Backend**: Flask (Python web framework)
- **AI/ML**: 
  - Google Gemini 1.5 Flash (LLM)
  - LangChain (RAG framework)
  - HuggingFace Embeddings
  - FAISS (Vector database)
- **Frontend**: HTML5, CSS3, JavaScript
- **Data Loading**: WebBaseLoader for medical websites
- **Session Management**: Flask sessions

## 🎯 API Endpoints

| Endpoint | Method | Description |
|----------|--------|-------------|
| `/` | GET | Main dashboard |
| `/query` | POST | Process health queries |
| `/suggestions` | GET | Get quick query suggestions |
| `/health-tips` | GET | Retrieve daily health tips |
| `/chat-history` | GET | Get user's chat history |
| `/clear-history` | POST | Clear chat history |

## 💡 Usage Examples

### Basic Query
```javascript
// POST /query
{
  "query": "What are the symptoms of high blood pressure?"
}
```

### Response Format
```javascript
{
  "answer": "High blood pressure symptoms include...",
  "sources": [
    {
      "content": "Source content excerpt...",
      "source": "Mayo Clinic"
    }
  ],
  "processing_time": 2.34
}
```

## 🔒 Security & Privacy

- **No Personal Data Storage**: Queries are processed in real-time
- **Session-based History**: Chat history stored only in browser sessions
- **Secure API Keys**: Environment variables for sensitive data
- **Medical Disclaimer**: Clear warnings about consulting healthcare professionals

## ⚠️ Medical Disclaimer

This application provides general health information for educational purposes only. It is not intended to:
- Replace professional medical advice
- Diagnose medical conditions
- Recommend specific treatments
- Provide emergency medical assistance

**Always consult qualified healthcare professionals for medical advice.**

## 🚀 Deployment

### Local Development
```bash
python app.py
```

### Production Deployment
1. Set `FLASK_ENV=production`
2. Use a production WSGI server (e.g., Gunicorn)
3. Configure proper environment variables
4. Set up reverse proxy (e.g., Nginx)

## 🤝 Contributing

1. Fork the repository
2. Create a feature branch (`git checkout -b feature/amazing-feature`)
3. Commit your changes (`git commit -m 'Add amazing feature'`)
4. Push to the branch (`git push origin feature/amazing-feature`)
5. Open a Pull Request

## 📝 License

This project is licensed under the MIT License - see the LICENSE file for details.

## 🆘 Troubleshooting

### Common Issues

**1. Gemini API Errors**
- Ensure your Google API key is valid
- Check API quotas and billing
- Verify model name is correct (`gemini-1.5-flash`)

**2. Slow Loading**
- Medical data loading may take time on first run
- Consider reducing the number of source URLs
- Check internet connection for web scraping

**3. Empty Responses**
- Verify medical sources are accessible
- Check if FAISS index was created successfully
- Ensure embeddings model downloaded correctly

### Debug Mode
```bash
export FLASK_DEBUG=1
python app.py
```

## 📞 Support

For support and questions:
- Create an issue on GitHub
- Check the troubleshooting section
- Review the medical disclaimer

---

**Built with ❤️ for better healthcare information access**