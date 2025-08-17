from django.shortcuts import render, redirect
import pickle
import os

MODEL_PATH = os.path.join(os.path.dirname(os.path.dirname(__file__)), 'templates', 'heart_disease_model.pkl')

def encode_sex(sex):
    return 1 if sex.strip().upper() == 'M' else 0

def encode_chest_pain_type(cpt):
    mapping = {'ATA': 0, 'NAP': 1, 'ASY': 2, 'TA': 3}
    return mapping.get(cpt.strip().upper(), 0)

def encode_resting_ecg(ecg):
    mapping = {'NORMAL': 0, 'ST': 1, 'LVH': 2}
    return mapping.get(ecg.strip().upper(), 0)

def index(request):
    result = None
    if request.method == 'POST':
        try:
            age = int(request.POST.get('age', 0))
            sex = encode_sex(request.POST.get('sex', 'M'))
            chest_pain_type = encode_chest_pain_type(request.POST.get('chest_pain_type', 'ATA'))
            resting_bp = int(request.POST.get('resting_bp', 0))
            cholesterol = int(request.POST.get('cholesterol', 0))
            resting_ecg = encode_resting_ecg(request.POST.get('resting_ecg', 'Normal'))

            X_input = [[age, sex, chest_pain_type, resting_bp, cholesterol, resting_ecg]]

            with open(MODEL_PATH, 'rb') as f:
                model = pickle.load(f)
            prediction = model.predict(X_input)[0]
            result = "Heart Disease" if prediction == 1 else "No Heart Disease"
            request.session['result'] = result
            return redirect('index')
        except Exception as e:
            result = f"Error: {e}"
            request.session['result'] = result
            return redirect('index')
    else:
        result = request.session.pop('result', None)
    return render(request, 'index.html', {'result': result})