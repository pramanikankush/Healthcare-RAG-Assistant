from flask import Flask, render_template, request, jsonify, session
from dotenv import load_dotenv
import os
import time
import json
from datetime import datetime
from langchain_google_genai import ChatGoogleGenerativeAI
from langchain_huggingface import HuggingFaceEmbeddings
from langchain.prompts import ChatPromptTemplate
from langchain_community.document_loaders import WebBaseLoader
from langchain.text_splitter import RecursiveCharacterTextSplitter
from langchain.chains import RetrievalQA
from langchain_community.vectorstores import FAISS

load_dotenv()

app = Flask(__name__)
app.secret_key = os.getenv('SECRET_KEY', 'healthcare-rag-secret-key')
os.environ['GOOGLE_API_KEY'] = os.getenv("GOOGLE_API_KEY")
os.environ['USER_AGENT'] = 'HealthcareRAG/1.0'

class HealthcareRAG:
    def __init__(self):
        self.embeddings = HuggingFaceEmbeddings(model_name="all-MiniLM-L6-v2")
        self.llm = ChatGoogleGenerativeAI(model="gemini-1.5-flash", temperature=0.2)
        self.db = None
        self.retrieval_chain = None
        self.load_medical_data()
    
    def load_medical_data(self):
        medical_urls = [
            "https://www.who.int/health-topics",
            "https://www.cdc.gov/healthyliving/index.html",
            "https://www.mayoclinic.org/diseases-conditions",
            "https://www.nhs.uk/conditions/",
            "https://www.webmd.com/a-to-z-guides/common-topics",
            "https://www.healthline.com/health",
            "https://medlineplus.gov/healthtopics.html",
            "https://www.hopkinsmedicine.org/health/conditions-and-diseases",
            "https://www.clevelandclinic.org/health/diseases",
            "https://www.nih.gov/health-information"
        ]
        
        documents = []
        for url in medical_urls:
            try:
                loader = WebBaseLoader(url)
                docs = loader.load()
                documents.extend(docs)
            except:
                continue
        
        if documents:
            text_splitter = RecursiveCharacterTextSplitter(chunk_size=500, chunk_overlap=50)
            splits = text_splitter.split_documents(documents[:5])  # Increased limit for more comprehensive data
            self.db = FAISS.from_documents(splits, self.embeddings)
            
            prompt = ChatPromptTemplate.from_template(
                """You are a healthcare assistant providing evidence-based medical information.
                Use the following medical sources to answer the question.
                Always mention the source and emphasize consulting healthcare professionals.
                
                Context: {context}
                Question: {question}
                
                Provide a clear, accurate answer with source attribution."""
            )
            
            self.retrieval_chain = RetrievalQA.from_chain_type(
                llm=self.llm,
                chain_type="stuff",
                retriever=self.db.as_retriever(),
                return_source_documents=True,
                chain_type_kwargs={"prompt": prompt}
            )

rag_system = HealthcareRAG()

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/query', methods=['POST'])
def query():
    try:
        user_query = request.json.get('query', '')
        if not user_query or not rag_system.retrieval_chain:
            return jsonify({'error': 'Invalid query or system not ready'})
        
        # Save to chat history
        if 'chat_history' not in session:
            session['chat_history'] = []
        
        start_time = time.time()
        response = rag_system.retrieval_chain.invoke({"query": user_query})
        processing_time = time.time() - start_time
        
        sources = []
        for doc in response.get('source_documents', []):
            sources.append({
                'content': doc.page_content[:200] + "...",
                'source': doc.metadata.get('source', 'Medical Database')
            })
        
        # Add to chat history
        chat_entry = {
            'query': user_query,
            'answer': response['result'][:300] + '...',
            'timestamp': datetime.now().strftime('%H:%M')
        }
        session['chat_history'].append(chat_entry)
        if len(session['chat_history']) > 10:  # Keep last 10 queries
            session['chat_history'] = session['chat_history'][-10:]
        
        return jsonify({
            'answer': response['result'],
            'sources': sources,
            'processing_time': round(processing_time, 2)
        })
    
    except Exception as e:
        return jsonify({'error': str(e)})

@app.route('/suggestions')
def get_suggestions():
    suggestions = [
        "What are the symptoms of high blood pressure?",
        "How to prevent heart disease?",
        "What is a healthy diet for diabetes?",
        "Signs of depression and anxiety",
        "How to improve sleep quality?",
        "What are the benefits of regular exercise?"
    ]
    return jsonify({'suggestions': suggestions})

@app.route('/health-tips')
def health_tips():
    tips = [
        {"title": "Stay Hydrated", "tip": "Drink 8-10 glasses of water daily for optimal health."},
        {"title": "Regular Exercise", "tip": "Aim for 150 minutes of moderate exercise per week."},
        {"title": "Balanced Diet", "tip": "Include fruits, vegetables, and whole grains in your meals."},
        {"title": "Quality Sleep", "tip": "Get 7-9 hours of sleep each night for better health."},
        {"title": "Stress Management", "tip": "Practice meditation or deep breathing to reduce stress."}
    ]
    return jsonify({'tips': tips})

@app.route('/chat-history')
def chat_history():
    history = session.get('chat_history', [])
    return jsonify({'history': history})

@app.route('/clear-history', methods=['POST'])
def clear_history():
    session['chat_history'] = []
    return jsonify({'success': True})

if __name__ == '__main__':
    port = int(os.environ.get('PORT', 5000))
    app.run(host='0.0.0.0', port=port, debug=False)