import mysql.connector

def get_database_connection():

    connection=mysql.connector.connect(

        host="gateway01.ap-southeast-1.prod.aws.tidbcloud.com",
        user="P4QMxtxBz4ECu9Q.root",
        password="SM97hvijjuLmTUZm",
        database="student_task_manager_new",
        port = 4000
    )

    return connection