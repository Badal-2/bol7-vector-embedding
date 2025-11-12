from django.db import models
from pgvector.django import VectorField


class CompanyDocument(models.Model):
    id = models.AutoField(primary_key=True)
    text = models.TextField()
    vector = VectorField(dimensions=768)  # Gemini embedding size
    metadata = models.JSONField(default=dict, blank=True)
    created_at = models.DateTimeField(auto_now_add=True)
    
    class Meta:
        db_table = 'company_documents'
        indexes = [
            models.Index(fields=['created_at']),
        ]
    
    def __str__(self):
        return f"{self.id}: {self.text[:50]}..."