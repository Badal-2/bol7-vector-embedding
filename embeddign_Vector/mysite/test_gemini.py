import google.generativeai as genai


API_KEY = "AIzaSyDSkzObkusR860KPD8qg9t1G0T7-HFNnpM"
genai.configure(api_key=API_KEY)



print("Testing Embedding Generation...\n")

text = "Taj Mahal is in Agra"

# Using text-embedding-004 (Latest model)
result = genai.embed_content(
    model="models/text-embedding-004",
    content=text,
    task_type="retrieval_document"
)

vector = result['embedding']

print(f"✅ SUCCESS!")
print(f"Text: '{text}'")
print(f"Vector dimensions: {len(vector)}")
print(f"First 10 values: {vector[:10]}")
print(f"\n🔥 Your Gemini API is working perfectly!")