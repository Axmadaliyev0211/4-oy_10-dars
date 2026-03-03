from telebot import TeleBot
from telebot.types import Message,ReplyKeyboardRemove
from telebot.handler_backends import State,StatesGroup
from telebot.storage import StateMemoryStorage
from telebot.custom_filters import StateFilter

from buttons import register_btn,phone_btn


TOKEN="8450775948:AAG1rSiQkzdw_ynlqtrnbttmB932L1AB5bM"

storage=StateMemoryStorage()

bot=TeleBot(TOKEN, state_storage=storage)
bot.add_custom_filter(StateFilter(bot))


class RegisterState(StatesGroup):
    full_name=State()
    phone_number=State()



@bot.message_handler(commands=["start"])
def start(message: Message):
    chat_id=message.chat.id
    full_name=message.from_user.full_name
    bot.send_message(chat_id, f"Assalomu alaykum {full_name}", reply_markup=register_btn())
    
    
@bot.message_handler(func=lambda message: message.text=="Ro'yxatdan o'tish")
def reaction_register(message: Message):
    chat_id=message.chat.id
    from_user_id=message.from_user.id
    
    bot.set_state(from_user_id, RegisterState.full_name, chat_id)
    bot.send_message(chat_id,"F.I.SH ni kiriting", reply_markup=ReplyKeyboardRemove())
    
    
@bot.message_handler(state=RegisterState.full_name)
def reaction_full_name(message: Message):
    chat_id=message.chat.id
    from_user_id=message.from_user.id
    
    with bot.retrieve_data(from_user_id,chat_id) as data:
        data["full_name"] = message.text
         
    bot.set_state(from_user_id, RegisterState.phone_number, chat_id)
    bot.send_message(chat_id, "Telefon raqamni yuboring", reply_markup=phone_btn())
    

@bot.message_handler(state=RegisterState.phone_number, content_types=["contact"])
def reaction_phone_number(message: Message):
    chat_id=message.chat.id
    from_user_id=message.from_user.id

    with bot.retrieve_data(from_user_id,chat_id) as data:
        data["phone_number"] = message.contact.phone_number
        
        phone_number=data.get("phone_number")
        full_name=data.get("full_name")
        
        
if __name__=="__main__":
    bot.infinity_polling()