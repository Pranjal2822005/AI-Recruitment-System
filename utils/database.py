import mysql.connector


def get_connection():

    connection = mysql.connector.connect(

        host="localhost",

        user="root",

        password="Root@2822005",

        database="ai_recruitment_system"

    )

    return connection