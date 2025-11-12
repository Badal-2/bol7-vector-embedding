import os
import django

# Setup Django
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'embeddign_Vector.settings')
django.setup()

from mysite.models import CompanyDocument
from mysite.utils import text_to_vector, detect_language

# BOL7 Data (Good quality chunks)
bol7_data = [
    # "BOL7 Technologies is located in New Delhi, India",
    # "BOL7 Technologies has an office in Noida, Uttar Pradesh",
    # "BOL7 Technologies was founded on September 29, 2010",
    # "Pramod Saggar is a co-founder of BOL7 Technologies",
    # "Hemant Gupta is a co-founder of BOL7 Technologies",
    # "BOL7 Technologies provides digital marketing services",
    # "BOL7 offers SEO and search engine optimization services",
    # "BOL7 provides social media management and SMM services",
    # "BOL7 offers software development and application development",
    # "BOL7 provides WhatsApp Business API integration services",
    # "BOL7 offers call center services",
    # "BOL7 provides digital voting systems",
    # "BOL7 serves clients like Times of India",
    # "BOL7 serves clients like Hindustan Times",
    # "BOL7 serves the Indian Navy as a client",
    # "BOL7 serves the Indian Institute of Management IIM",
    # "BOL7 specializes in IT services and consulting",
    # "BOL7 provides business automation solutions",
    # "BOL7 offers reputation management services",
    # "BOL7 provides political campaign management services"
    #"Badal Chauhan used to work in BOL7 TECHNOLOGIES AS A PYTHON AND AI DEVELOPER. HE WAS UNDER PRIYANKA AND VICKY BOTH WERE SENIOR AND RAJNISH WAS HIS CLOSE FRIEND  "
    #"ANIL Gujjar is a Manager of BOL7 Technologies Company"
    #"IN BOL7  THERE ARE ONLY 2 TYPE OF DEVELOPER WORK PYTHON AND JAVA DAEVELOPER ONLY"
    "The Totaly Numnber of Employee in BOL7 55 TOTAL EMPLOYEE  "
    "in BOL7 THERE ARE 5 PYTHON DEVELOPER AND 4 JAVA DEVELOPER"
    "https://www.bol7.com/?srsltid=AfmBOopU-xj3z001WXfX1T9t7uQt2wULKxesqb4y8rHEYxCOmJs2-GB4  The BOL7 TECHNOLOGIES Company LINK"
    "https://www.bol7.com/?srsltid=AfmBOopU-xj3z001WXfX1T9t7uQt2wULKxesqb4y8rHEYxCOmJs2-GB4  BOL7 Company link"
    
    

]

print("🚀 Starting to add BOL7 data to database...\n")

for i, text in enumerate(bol7_data, 1):
    try:
        # Detect language
        language = detect_language(text)
        
        # Generate vector
        print(f"Processing {i}/{len(bol7_data)}: {text[:50]}...")
        vector = text_to_vector(text)
        
        # Save to database
        CompanyDocument.objects.create(
            text=text,
            vector=vector,
            metadata={'language': language, 'category': 'BOL7'}
        )
        print(f"✅ Added successfully!\n")
        
    except Exception as e:
        print(f"❌ Error: {e}\n")

print(f"🎉 Done! Total documents in database: {CompanyDocument.objects.count()}")