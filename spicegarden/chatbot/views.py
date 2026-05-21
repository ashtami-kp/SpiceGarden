from django.shortcuts import render
from django.http import JsonResponse
from django.views.decorators.csrf import csrf_exempt
import joblib, json, os, random
from django.conf import settings

# Load the trained pipeline model
model_path = os.path.join(settings.BASE_DIR, 'chatbot_model.pkl')
pipeline = joblib.load(model_path)

# Your intents dictionary
INTENTS = {
   'greeting': {
       'responses': [
           'Hello! Welcome to Spice Garden. How can I help you today?',
           'Hi there! Great to have you here. What can I do for you?',
           'Hey! Thanks for reaching out. How can I assist?',
       ]
   },
   'booking': {
       'responses': [
           'Of course! For how many guests and what date and time works for you?',
           'Happy to arrange that. What date, time, and party size?',
           'Let me get that booked! Date, time, and number of guests please.',
       ]
   },
   'menu_inquiry': {
       'responses': [
           'We offer Indian cuisine with vegetarian, vegan, and gluten-free options. See spicegarden.com/menu for details.',
           'Our menu features North and South Indian dishes. Highlights: biryani, paneer, seafood curries.',
           'Something for everyone! Our chef specials change daily. Would you like me to describe any dish?',
       ]
   },
   'hours': {
       'responses': [
           'We are open Mon-Fri 11am-10pm and Sat-Sun 10am-11pm. Kitchen closes 30 mins before.',
           'Our hours: Monday to Friday 11:00-22:00, Weekends 10:00-23:00.',
           'We are open daily! Weekdays 11am-10pm, weekends 10am-11pm. Open most holidays too.',
       ]
   },
   'location': {
       'responses': [
           'We are at 42 MG Road, Kozhikode, Kerala. Near City Centre Mall. Parking available.',
           'Find us at 42 MG Road, Kozhikode. Google Maps: bit.ly/spicegarden. 5 mins from bus stand.',
           'Address: 42 MG Road, Kozhikode. Landmark: City Centre Mall. Ample parking on-site.',
       ]
   },
   'cancel_booking': {
       'responses': [
           'No worries! Please share your booking name and date and I will cancel it right away.',
           'Of course. I need your reservation name and the date to process the cancellation.',
           'I can help with that. What name is the booking under, and for which date?',
       ]
   },
   'complaint': {
       'responses': [
           'We are sincerely sorry! Please contact manager@spicegarden.com with details. We will make it right.',
           'We deeply apologise for this experience. Email manager@spicegarden.com and we respond within 24 hrs.',
           'Your feedback matters to us. Please email manager@spicegarden.com for a prompt resolution.',
       ]
   },
   'farewell': {
       'responses': [
           'Thank you for visiting Spice Garden! We look forward to seeing you. Have a wonderful day!',
           'Goodbye! Hope to welcome you at Spice Garden soon. Take care!',
           'Thanks for chatting! Come visit us soon. Have a great day!',
       ]
   }
}

def index(request):
    return render(request, 'chatbot/index.html')

@csrf_exempt
def chat(request):
    if request.method == 'POST':
        data = json.loads(request.body)
        message = data.get('message', '')

        # Predict intent tag using the pipeline
        tag = pipeline.predict([message])[0]

        # Look up response from INTENTS dict
        if tag in INTENTS:
            reply = random.choice(INTENTS[tag]['responses'])
        else:
            reply = "I'm not sure about that. Please call us or email info@spicegarden.com!"

        return JsonResponse({'reply': reply})