INTENTS = {
   'greeting': {
       'examples': [
           'hello', 'hi there', 'hey', 'good morning', 'good evening',
           'howdy', 'hi how are you', 'hello there', 'what is up',
           'greetings', 'good afternoon', 'hi bot', 'hello can you help me',
           'hey I need help', 'good day', 'morning', 'evening', 'yo',
           'hi there how are things', 'hey what is going on',
       ],
       'responses': [
           'Hello! Welcome to Spice Garden. How can I help you today?',
           'Hi there! Great to have you here. What can I do for you?',
           'Hey! Thanks for reaching out. How can I assist?',
       ]
   },
   'booking': {
       'examples': [
           'I want to make a reservation', 'book a table for two',
           'can I reserve a table', 'I need a table for tonight',
           'reservation for four people', 'book table for Saturday',
           'make a booking please', 'table reservation needed',
           'I want to book for 6 people', 'reserve a table for 3',
           'need a table this Friday evening', 'booking for tomorrow',
           'can you book a table for my family', 'dinner reservation tonight',
           'reserve table for anniversary', 'table for two please',
           'need reservation for birthday party', 'book for lunch',
           'want to reserve a spot', 'looking to make a booking',
       ],
       'responses': [
           'Of course! For how many guests and what date and time works for you?',
           'Happy to arrange that. What date, time, and party size?',
           'Let me get that booked! Date, time, and number of guests please.',
       ]
   },
   'menu_inquiry': {
       'examples': [
           'what is on the menu', 'do you have vegetarian options',
           'what food do you serve', 'show me your menu',
           'do you have vegan dishes', 'what are your specials today',
           'what cuisine do you offer', 'tell me about your food',
           'do you have gluten free options', 'most popular dishes',
           'is there a kids menu', 'what drinks are available',
           'do you serve alcohol', 'what is your signature dish',
           'any seafood options', 'lunch specials available',
           'dinner menu please', 'desserts on offer', 'buffet options',
       ],
       'responses': [
           'We offer Indian cuisine with vegetarian, vegan, and gluten-free options. See spicegarden.com/menu for details.',
           'Our menu features North and South Indian dishes. Highlights: biryani, paneer, seafood curries.',
           'Something for everyone! Our chef specials change daily. Would you like me to describe any dish?',
       ]
   },
   'hours': {
       'examples': [
           'what time do you open', 'when do you close',
           'are you open on Sunday', 'opening hours please',
           'what are your business hours', 'when can I visit',
           'open on public holidays', 'what is your closing time',
           'are you open now', 'last order time', 'open Christmas day',
           'hours of operation', 'what time does kitchen close',
           'dinner service hours', 'open for breakfast', 'open today',
           'till what time are you serving', 'late night hours available',
       ],
       'responses': [
           'We are open Mon-Fri 11am-10pm and Sat-Sun 10am-11pm. Kitchen closes 30 mins before.',
           'Our hours: Monday to Friday 11:00-22:00, Weekends 10:00-23:00.',
           'We are open daily! Weekdays 11am-10pm, weekends 10am-11pm. Open most holidays too.',
       ]
   },
   'location': {
       'examples': [
           'where are you located', 'what is your address',
           'how do I get there', 'where is the restaurant',
           'directions to your place', 'nearest metro to you',
           'which area are you in', 'your pin code please',
           'location please', 'far from airport', 'find on google maps',
           'parking near you', 'how to reach by bus', 'exact address',
           'which city are you in', 'near which landmark',
           'navigation to restaurant', 'delivery area coverage',
       ],
       'responses': [
           'We are at 42 MG Road, Kozhikode, Kerala. Near City Centre Mall. Parking available.',
           'Find us at 42 MG Road, Kozhikode. Google Maps: bit.ly/spicegarden. 5 mins from bus stand.',
           'Address: 42 MG Road, Kozhikode. Landmark: City Centre Mall. Ample parking on-site.',
       ]
   },
   'cancel_booking': {
       'examples': [
           'I want to cancel my reservation', 'cancel my booking',
           'need to cancel my table', 'please cancel reservation',
           'cannot make it tonight please cancel', 'reservation cancellation',
           'cancel the booking I made', 'need to cancel dinner reservation',
           'unfortunately have to cancel', 'remove my booking please',
           'cancel table for tomorrow', 'something came up need to cancel',
           'cancel reservation for Saturday', 'I need to change my booking',
           'cancel tonight please', 'reservation not needed anymore',
           'can I get a refund on booking', 'want to reschedule my table',
       ],
       'responses': [
           'No worries! Please share your booking name and date and I will cancel it right away.',
           'Of course. I need your reservation name and the date to process the cancellation.',
           'I can help with that. What name is the booking under, and for which date?',
       ]
   },
   'complaint': {
       'examples': [
           'the food was bad', 'I had a terrible experience',
           'service is very slow', 'the waiter was rude',
           'not happy with my order', 'food arrived cold',
           'restaurant was dirty', 'I want to complain',
           'very disappointed with service', 'wrong order delivered',
           'overcharged on my bill', 'waited too long for food',
           'not satisfied with quality', 'taste was awful',
           'hygiene issue', 'this is unacceptable', 'never coming back',
           'food poisoning happened', 'terrible customer service',
       ],
       'responses': [
           'We are sincerely sorry! Please contact manager@spicegarden.com with details. We will make it right.',
           'We deeply apologise for this experience. Email manager@spicegarden.com and we respond within 24 hrs.',
           'Your feedback matters to us. Please email manager@spicegarden.com for a prompt resolution.',
       ]
   },
   'farewell': {
       'examples': [
           'goodbye', 'bye', 'see you later', 'thanks bye',
           'that is all I needed', 'thank you goodbye', 'ok bye',
           'see you soon', 'have a nice day', 'thanks for your help',
           'ciao', 'later', 'thank you so much', 'cheers bye',
           'good night', 'I am done', 'all sorted thank you', 'take care',
           'thanks a lot', 'much appreciated goodbye',
       ],
       'responses': [
           'Thank you for visiting Spice Garden! We look forward to seeing you. Have a wonderful day!',
           'Goodbye! Hope to welcome you at Spice Garden soon. Take care!',
           'Thanks for chatting! Come visit us soon. Have a great day!',
       ]
   }
}