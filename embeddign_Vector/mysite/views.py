from django.shortcuts import render
from django.http import JsonResponse
from django.views.decorators.csrf import csrf_exempt
import json
from .models import CompanyDocument
from .utils import text_to_vector, detect_language, calculate_similarity
from .utils import text_to_vector, detect_language, calculate_similarity, generate_llm_response


def index(request):
    """Render main page"""
    return render(request, 'index.html')

@csrf_exempt
def search_documents(request):
    """Search similar documents and generate LLM response (RAG)"""
    if request.method == 'POST':
        try:
            data = json.loads(request.body)
            query = data.get('query', '').strip()
            top_k = int(data.get('top_k', 2))
            
            if not query:
                return JsonResponse({'error': 'Query is required'}, status=400)
            
            # Validate query length
            if len(query) < 3:
                return JsonResponse({
                    'error': 'Please enter a more specific question (at least 3 characters)'
                }, status=400)
            
            # Detect language
            language = detect_language(query)
            
            # Generate query vector
            query_vector = text_to_vector(query)
            
            # Get all documents
            documents = CompanyDocument.objects.all()
            
            if not documents.exists():
                return JsonResponse({
                    'success': True,
                    'query': query,
                    'query_language': language,
                    'query_vector_preview': [float(x) for x in query_vector[:10]],
                    'results': [],
                    'llm_response': 'No information available in the database.',
                    'message': 'No documents found in database'
                })
            
            # Calculate similarities
            results = []
            for doc in documents:
                similarity = calculate_similarity(query_vector, doc.vector)
                similarity_percent = round(float(similarity) * 100, 2)
                
                # Only include if similarity > 30% (threshold)
                if similarity_percent > 60:
                    results.append({
                        'id': doc.id,
                        'text': doc.text,
                        'similarity': similarity_percent,
                        'language': doc.metadata.get('language', 'Unknown'),
                        'vector_preview': [float(x) for x in doc.vector[:10]]
                    })
            
            # Sort by similarity and get top K
            results = sorted(results, key=lambda x: x['similarity'], reverse=True)[:top_k]
            
            # Generate LLM response using RAG
            if results:
                llm_response = generate_llm_response(query, results)
            else:
                llm_response = "I couldn't find relevant information to answer your question. Please try asking something else."
            
            return JsonResponse({
                'success': True,
                'query': query,
                'query_language': language,
                'query_vector_preview': [float(x) for x in query_vector[:10]],
                'total_documents': documents.count(),
                'results': results,
                'llm_response': llm_response
            })
            
        except Exception as e:
            return JsonResponse({'error': str(e)}, status=500)
    
    return JsonResponse({'error': 'POST method required'}, status=405)