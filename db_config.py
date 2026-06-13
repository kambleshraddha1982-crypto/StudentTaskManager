import mysql.connector

def get_database_connection():
     
    connection = mysql.connector.connect(
        host="gateway01.ap-southeast-1.prod.aws.tidbcloud.com",
        user="eWZntAxHLg1c2AB.root",
        password="PQaoWkJz0NrpeGk8",
        database="student_task_manager",
        port=4000
    )
    return connection