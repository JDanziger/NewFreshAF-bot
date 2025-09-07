from telegram.ext import ApplicationBuilder, CommandHandler, CallbackQueryHandler
import database

import json
import pvp_poll
import admin_only
import trainernames
import language_support as lan

pvprequests = {}
competitors = {}

""" Load the token that we use to communicate with our bot """
with open('config.json') as json_config_file:
    config = json.load(json_config_file)

responses = lan.responses
""" Load the currently supported languages """
supported_languages = lan.supported_languages

""" 
Send the start message to a user is he starts the bot. This message is also sent 
when a user types /help
"""
async def start(update, context):
    language = database.get_language(update.message.chat_id)
    response = ''
    response = response.join(responses[language]['start'])
    await context.bot.send_message(parse_mode='Markdown', chat_id=update.message.chat_id, text=response)

def main():
    # Use your bot token here
    application = ApplicationBuilder().token(config['token']).build()

    # Register the /start command
    application.add_handler(CommandHandler("start", start))
    application.add_handler(CommandHandler("help", start))

    # Show Version
    application.add_handler(CommandHandler('adminhelp', admin_only.admin_help))
    # Admin routine to float all polls to the bottom
    application.add_handler(CommandHandler('version', admin_only.version))
    # Create a maintenance request
    application.add_handler(CommandHandler('maint', admin_only.maintenance))
    # Admin routine to float all polls to the bottom
    application.add_handler(CommandHandler('floatall', admin_only.floatall))
    # Create a pvp request
    application.add_handler(CommandHandler('pvp', pvp_poll.pvp))
    # Add/removes a competitor if he clicks on fight
    application.add_handler(CallbackQueryHandler(pvp_poll.add_competitor, pattern='fight'))
    # Remove player from poll (Leave Option)
    application.add_handler(CallbackQueryHandler(pvp_poll.remove_competitor, pattern='leave'))
    # Deletes a pvp request - TODO: Admins should be able to delete requests
    application.add_handler(CallbackQueryHandler(pvp_poll.delete_poll, pattern='delete'))
    # Notify battler that you will be sending.
    application.add_handler(CallbackQueryHandler(pvp_poll.sending, pattern='sending'))
    # Send thanks to the battler
    application.add_handler(CallbackQueryHandler(pvp_poll.thanks, pattern='thanks'))
    #Check if there are any outdated pvp requests which we want to delete
    application.job_queue.run_repeating(pvp_poll.auto_delete, interval=300, first=0)
    #Check to see if there are any polls to float
    application.job_queue.run_repeating(pvp_poll.float_poll, interval=120, first=0)

    #Setting Trainer name and Trainer code
    application.add_handler(CommandHandler("trainername", trainernames.add_trainername))
    application.add_handler(CommandHandler("trainercode", trainernames.add_trainercode))


    # Run the bot until you send a signal to stop
    application.run_polling()

if __name__ == '__main__':
    main()