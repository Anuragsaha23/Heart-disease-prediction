from django.db import models
from django.contrib.auth.models import User

class HeartDiseasePrediction(models.Model):
    # Choices for categorical fields
    GENDER_CHOICES = [
        ('M', 'Male'),
        ('F', 'Female'),
    ]
    
    CHEST_PAIN_CHOICES = [
        ('ATA', 'Atypical Angina'),
        ('NAP', 'Non-Anginal Pain'),
        ('ASY', 'Asymptomatic'),
        ('TA', 'Typical Angina'),
    ]
    
    RESTING_ECG_CHOICES = [
        ('Normal', 'Normal'),
        ('ST', 'ST-T Wave Abnormality'),
        ('LVH', 'Left Ventricular Hypertrophy'),
    ]
    
    EXERCISE_ANGINA_CHOICES = [
        ('Y', 'Yes'),
        ('N', 'No'),
    ]
    
    ST_SLOPE_CHOICES = [
        ('Up', 'Upsloping'),
        ('Flat', 'Flat'),
        ('Down', 'Downsloping'),
    ]
    
    FASTING_BS_CHOICES = [
        (0, 'False (≤120 mg/dl)'),
        (1, 'True (>120 mg/dl)'),
    ]
    
    # Patient information fields
    user = models.ForeignKey(User, on_delete=models.CASCADE, null=True, blank=True)
    patient_name = models.CharField(max_length=100)
    age = models.IntegerField()
    sex = models.CharField(max_length=1, choices=GENDER_CHOICES)
    
    # Medical parameters
    chest_pain_type = models.CharField(max_length=3, choices=CHEST_PAIN_CHOICES)
    resting_bp = models.IntegerField(help_text="Resting blood pressure (mm Hg)")
    cholesterol = models.IntegerField(help_text="Serum cholesterol (mg/dl)")
    fasting_bs = models.IntegerField(choices=FASTING_BS_CHOICES, help_text="Fasting blood sugar")
    resting_ecg = models.CharField(max_length=10, choices=RESTING_ECG_CHOICES, help_text="Resting ECG results")
    max_hr = models.IntegerField(help_text="Maximum heart rate achieved")
    exercise_angina = models.CharField(max_length=1, choices=EXERCISE_ANGINA_CHOICES, help_text="Exercise-induced angina")
    oldpeak = models.FloatField(help_text="ST depression induced by exercise relative to rest")
    st_slope = models.CharField(max_length=4, choices=ST_SLOPE_CHOICES, help_text="Slope of peak exercise ST segment")
    
    # Prediction results
    prediction = models.IntegerField(null=True, blank=True)  # 0 or 1
    probability = models.FloatField(null=True, blank=True)  # Probability of heart disease
    risk_level = models.CharField(max_length=10, null=True, blank=True)  # Low, Medium, High
    
    # Metadata
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    
    class Meta:
        ordering = ['-created_at']
        
    def __str__(self):
        return f"{self.patient_name} - {self.get_prediction_display()}"
    
    def get_prediction_display(self):
        if self.prediction is None:
            return "Not Predicted"
        return "Heart Disease Risk" if self.prediction == 1 else "No Heart Disease Risk"
    
    def get_risk_level(self):
        if self.probability is None:
            return "Unknown"
        elif self.probability < 0.3:
            return "Low"
        elif self.probability < 0.7:
            return "Medium"
        else:
            return "High"
    
    def save(self, *args, **kwargs):
        # Set risk level based on probability
        if self.probability is not None:
            self.risk_level = self.get_risk_level()
        super().save(*args, **kwargs)

class PredictionHistory(models.Model):
    prediction = models.ForeignKey(HeartDiseasePrediction, on_delete=models.CASCADE)
    timestamp = models.DateTimeField(auto_now_add=True)
    notes = models.TextField(blank=True)
    
    class Meta:
        ordering = ['-timestamp']
        verbose_name_plural = "Prediction Histories"
    
    def __str__(self):
        return f"History for {self.prediction.patient_name} - {self.timestamp}"