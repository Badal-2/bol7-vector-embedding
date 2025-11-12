import google.generativeai as genai
from django.conf import settings
from langdetect import detect
import numpy as np

# Configure Gemini
genai.configure(api_key=settings.GEMINI_API_KEY)



def text_to_vector(text):
    """Convert text to vector embedding using Gemini"""
    try:
        result = genai.embed_content(
            model="models/text-embedding-004",
            content=text,
            task_type="retrieval_document"
        )
        return result['embedding']
    except Exception as e:
        raise Exception(f"Embedding generation failed: {str(e)}")

def detect_language(text):
    try:
        lang = detect(text)
        lang_names = {
            'en': 'English',
            'hi': 'Hindi',
            'es': 'Spanish',
            'fr': 'French',
            'de': 'German',
            'zh-cn': 'Chinese',
            'ar': 'Arabic',
            'bn': 'Bengali',
            'pa': 'Punjabi',
            'ur': 'Urdu',
            'ru': 'Russian'
        }
        return lang_names.get(lang, lang.upper())
    except:
        return "Unknown"

def calculate_similarity(vec1, vec2):
    vec1 = np.array(vec1)
    vec2 = np.array(vec2)
    
    dot_product = np.dot(vec1, vec2)
    norm1 = np.linalg.norm(vec1)
    norm2 = np.linalg.norm(vec2)
    
    similarity = dot_product / (norm1 * norm2)
    return float(similarity)

def generate_llm_response(query, context_documents):
    """Generate natural language response using LLM (RAG)"""
    try:
        # Prepare context from retrieved documents
        context = "\n\n".join([doc['text'] for doc in context_documents])
        
        # Create prompt
        prompt = f"""You are a helpful assistant. Answer the user's question based on the provided context.

Context:
{context}

User Question: {query}

Answer (be concise and natural):"""
        
        # Generate response using Gemini
        model = genai.GenerativeModel('gemini-2.0-flash')
        response = model.generate_content(prompt)
        
        return response.text
    
    except Exception as e:
        return f"Sorry, I couldn't generate a response. Error: {str(e)}"