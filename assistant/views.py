from django.shortcuts import render
from django.http import JsonResponse
from django.views.decorators.csrf import csrf_exempt
import json
from .rag_pipeline import ask_from_rag
from .rag_utils import load_and_embed_documents, query_documents

def simple_retrieve_response(question):
    if "SAR 2.1" in question:
        return "SAR 2.1 requires details about Program Outcomes and their alignment."
    elif "CO-PO" in question:
        return "CO-PO mapping involves aligning Course Outcomes to Program Outcomes with justification."
    else:
        return "Please refer to the NBA manual for more information on this section."


@csrf_exempt
def rag_query(request):
    if request.method == "POST":
        try:
            data = json.loads(request.body)
            question = data.get("question", "")
            response = simple_retrieve_response(question)
            return JsonResponse({"response": response})
        except Exception as e:
            return JsonResponse({"error": str(e)}, status=400)
    else:
        return JsonResponse({"error": "Only POST allowed"}, status=405)


db = load_and_embed_documents()

@csrf_exempt
def ask_assistant(request):
    if request.method == 'POST':
        body = json.loads(request.body)
        question = body.get('question', '')

        docs = query_documents(db, question)
        answer = "\n\n".join([doc.page_content for doc in docs])

        return JsonResponse({'response': answer})
    return JsonResponse({'error': 'Only POST method allowed'}, status=405)
