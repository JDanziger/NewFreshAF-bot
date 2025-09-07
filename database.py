# -*- coding: utf-8 -*-
import logging
logging.basicConfig(filename='log.log', format='%(asctime)s - %(levelname)s - %(message)s', level=logging.INFO)
logger = logging.getLogger('Info')
import os, sqlite3
import language_support

jsonresponse = language_support.responses

""" 
Create a database and initialise the tables - This is mainly used for setting up own instances of the bot 
The database contains three tables
- Names    - Maps the TelegramID of users to their respective Trainername and Trainercode
- Username - Stores the SilphID of a username (currently not used until Silph releases an API)
"""
def create_db():
    connection = sqlite3.connect("www/names.db")
    cursor = connection.cursor()
    sql = "CREATE TABLE `Names` (`TelegramID` INT PRIMARY KEY NOT NULL, `Trainername` TEXT, `Trainercode` INT(12))"
    cursor.execute(sql)
    connection.commit()
    connection.close()
"""
Retrieves the language settings of a group - return english by default
"""
def get_language(group_id):
    return 'en'

""" Connect to the database """
def connect():
    # Check, if we have a database. If it doesn't exist, create one
    if not os.path.exists("www/names.db"):
        logger.info("Datenbank names.db nicht vorhanden - Datenbank wird anglegt.")
        create_db()
    """ Connect to MySQL database """
    try:
        conn = sqlite3.connect("www/names.db")
        return conn
    except:
        logger.info("Error while connecting to database")
