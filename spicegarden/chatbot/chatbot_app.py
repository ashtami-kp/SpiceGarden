import random, pickle
from chatbot_intents import INTENTS
from chatbot_preprocess import preprocess
 
class RestaurantBot:
   FALLBACKS = [
       'Could you rephrase that? I want to help!',
       'I am not sure I understood. Try asking about booking, menu, hours or location.',
       'Hmm, I did not quite catch that. Could you be more specific?',
   ]
 
   def __init__(self, model_path='chatbot_model.pkl', threshold=0.45):
       with open(model_path,'rb') as f:
           self.model = pickle.load(f)
       self.threshold = threshold
       self.context   = None
       self.history   = []
 
   def predict(self, text):
       cleaned = preprocess(text)
       probs   = self.model.predict_proba([cleaned])[0]
       intent  = self.model.classes_[probs.argmax()]
       conf    = probs.max()
       return intent, conf
 
   def respond(self, text):
       intent, conf = self.predict(text)
 
       if conf < self.threshold:
           # Context-aware fallback
           if self.context == 'booking':
               reply = 'For the booking I need: date, time, and number of guests.'
           elif self.context == 'cancel_booking':
               reply = 'To cancel I need your booking name and date.'
           else:
               reply = random.choice(self.FALLBACKS)
           display_intent = 'unknown'
       else:
           reply = random.choice(INTENTS[intent]['responses'])
           self.context = intent
           display_intent = intent
 
       self.history.append({'user':text,'intent':display_intent,'conf':conf,'bot':reply})
       return reply, display_intent, conf
 
 
def run():
   print('=' * 58)
   print('  Spice Garden Restaurant Assistant')
   print('  Commands: quit | debug | history | clear')
   print('=' * 58)
 
   bot   = RestaurantBot()
   debug = False
 
   # Greeting
   reply, _, _ = bot.respond('hello')
   print(f'Bot: {reply}\n')
 
   while True:
       user = input('You: ').strip()
       if not user: continue
 
       if user.lower() == 'quit':
           print('Bot: Goodbye! Have a wonderful day!')
           break
       elif user.lower() == 'debug':
           debug = not debug
           print(f'  [Debug: {"ON" if debug else "OFF"}]\n')
           continue
       elif user.lower() == 'history':
           print('\n--- Conversation Log ---')
           for i, t in enumerate(bot.history, 1):
               print(f'  {i}. You: {t["user"]}')
               print(f'     Intent={t["intent"]} Conf={t["conf"]:.0%}')
               print(f'     Bot: {t["bot"]}')
           print()
           continue
       elif user.lower() == 'clear':
           bot.history.clear()
           bot.context = None
           print('  [History cleared]\n')
           continue
 
       reply, intent, conf = bot.respond(user)
       print(f'Bot: {reply}')
       if debug:
           print(f'  [intent={intent}  confidence={conf:.1%}]')
       print()
 
if __name__ == '__main__':
   run()