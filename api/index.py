import os
import telebot
import random
from flask import Flask, request
from telebot.types import InlineKeyboardMarkup, InlineKeyboardButton

# Vercel will inject your token securely via Environment Variables
TOKEN = os.environ.get('BOT_TOKEN')
bot = telebot.TeleBot(TOKEN, threaded=False)
app = Flask(__name__)

# --- Updated Data Banks (10 questions each) ---
NDA_QUESTIONS = [
    "What is the derivative of sin(x^2)?",
    "Who was the first recipient of the Oscar Award?",
    "Which layer of the atmosphere reflects radio waves?",
    "In which year was the Quit India Movement launched?",
    "What is the value of log(1)?",
    "Which river is known as the 'Sorrow of Bihar'?",
    "What is the SI unit of power?",
    "Name the fundamental rights guaranteed by the Indian Constitution.",
    "Who wrote the book 'Discovery of India'?",
    "Which planet is known as the Red Planet?"
]

AFCAT_QUESTIONS = [
    "Find the odd one out: Car, Bicycle, Truck, Bus.",
    "What is the capital of Uzbekistan?",
    "What is a synonym for the word 'Vibrant'?",
    "If the code for 'APPLE' is 'BQQMF', what is the code for 'ORANGE'?",
    "Who was the first woman Air Marshal of the IAF?",
    "Which sport is associated with the term 'Deuce'?",
    "What is the chemical name of common salt?",
    "What is the antonym of 'Zenith'?",
    "Which state is the largest producer of tea in India?",
    "Who was the first Indian to travel into space?"
]

CDS_QUESTIONS = [
    "Mention the types of writs issued by the Supreme Court or High Court.",
    "Who was the Governor-General of India during the 1857 revolt?",
    "Which article of the Constitution provides for the Election Commission?",
    "Name the boundary line between India and China.",
    "What is the tenure of a member of the Rajya Sabha?",
    "Which element is used in the lead of a pencil?",
    "Who is known as the 'Grand Old Man of India'?",
    "What is the full form of NITI Aayog?",
    "Which is the highest mountain peak in India?",
    "When did the First Battle of Panipat take place and who were the combatants?"
]

SSB_QUESTIONS = [
    "Tell name of 5 planets?",
    "Tell me about your participation in extra-curricular activities in school/college.",
    "How do you contribute to your household chores daily?",
    "What are three qualities you like about your best friend?",
    "How exactly did you prepare for this SSB interview?",
    "Describe a real-life situation where you showed personal initiative.",
    "What was best day of your life?",
    "Tell me about your relationship with your siblings and parents.",
    "What is your opinion on current international relations regarding India?",
    "If you are not selected this time, what is your specific backup plan?"
]

# --- Step 1: Start Command & New Menu ---
@bot.message_handler(commands=['start'])
def send_welcome(message):
    markup = InlineKeyboardMarkup(row_width=2)
    btn_nda = InlineKeyboardButton("NDA Questions", callback_data="btn_nda")
    btn_afcat = InlineKeyboardButton("AFCAT Questions", callback_data="btn_afcat")
    btn_cds = InlineKeyboardButton("CDS Questions", callback_data="btn_cds")
    btn_ssb = InlineKeyboardButton("SSB Questions", callback_data="btn_ssb")
    
    markup.add(btn_nda, btn_afcat, btn_cds, btn_ssb)
    
    welcome_text = (
        "Welcome to the NDA, CDS, AFCAT, and SSB Preparation Bot!\n\n"
        "Please select a category below to begin your practice:"
    )
    
    bot.send_message(
        message.chat.id, 
        welcome_text, 
        reply_markup=markup,
        disable_web_page_preview=False
    )

# --- Step 2: Handle Updated Button Clicks ---
@bot.callback_query_handler(func=lambda call: True)
def handle_query(call):
    bot.answer_callback_query(call.id)
    
    if call.data == "btn_nda":
        question = random.choice(NDA_QUESTIONS)
        bot.send_message(call.message.chat.id, f"NDA Practice Question:\n\n{question}\n\nType your answer below.")
        
    elif call.data == "btn_afcat":
        question = random.choice(AFCAT_QUESTIONS)
        bot.send_message(call.message.chat.id, f"AFCAT Practice Question:\n\n{question}\n\nType your answer below.")
        
    elif call.data == "btn_cds":
        question = random.choice(CDS_QUESTIONS)
        bot.send_message(call.message.chat.id, f"CDS Practice Question:\n\n{question}\n\nType your answer below.")
        
    elif call.data == "btn_ssb":
        question = random.choice(SSB_QUESTIONS)
        bot.send_message(call.message.chat.id, f"SSB Interview Question:\n\n{question}\n\nPractice answering out loud or type it below.")

# --- Step 3: Handle User Text Input & Prompt Next ---
@bot.message_handler(func=lambda message: True)
def handle_text(message):
    response_text = (
        "Response recorded.\n\n"
        "To practice another question, tap /start to open the main menu again."
    )
    
    bot.send_message(
        message.chat.id,
        response_text,
        disable_web_page_preview=False 
    )

# --- Webhook Server Routing for Vercel ---
@app.route('/')
def home():
    return "Bot is running on Vercel via Webhooks!"

@app.route(f'/{TOKEN}', methods=['POST'])
def webhook():
    if request.headers.get('content-type') == 'application/json':
        json_string = request.get_data().decode('utf-8')
        update = telebot.types.Update.de_json(json_string)
        bot.process_new_updates([update])
        return '!', 200
    else:
        return 'Error: Invalid content type', 403
