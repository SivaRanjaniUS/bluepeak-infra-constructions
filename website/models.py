from django.db import models
from django.core.validators import RegexValidator


class Consultation(models.Model):

    PROJECT_TYPES = [
        ('Residential', 'Residential'),
        ('Commercial', 'Commercial'),
        ('Renovation', 'Renovation'),
        ('Interior', 'Interior'),
    ]

    LOCATIONS = [
        ('Chennai', 'Chennai'),
        ('Bangalore', 'Bangalore'),
        ('Hyderabad', 'Hyderabad'),
        ('Mumbai', 'Mumbai'),
        ('Delhi NCR', 'Delhi NCR'),
        ('Other Cities', 'Other Cities'),
    ]

    STATUS_CHOICES = [
        ('Pending', 'Pending'),
        ('Contacted', 'Contacted'),
        ('Completed', 'Completed'),
    ]

    SOURCE_CHOICES = [
        ('Home', 'Home'),
        ('Contact', 'Contact'),
    ]

    name = models.CharField(max_length=100)

    email = models.EmailField(blank=True)

    phone = models.CharField(
        max_length=10,
        validators=[
            RegexValidator(
                regex=r'^[6-9][0-9]{9}$',
                message='Enter a valid 10-digit Indian mobile number.'
            )
        ]
    )

    project_type = models.CharField(
        max_length=30,
        choices=PROJECT_TYPES
    )

    location = models.CharField(
        max_length=30,
        choices=LOCATIONS
    )

    message = models.TextField(blank=True)

    source = models.CharField(
        max_length=20,
        choices=SOURCE_CHOICES,
        default='Home'
    )

    status = models.CharField(
        max_length=20,
        choices=STATUS_CHOICES,
        default='Pending'
    )

    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ['-created_at']

    def __str__(self):
        return f"{self.name} - {self.project_type}"