'part2: connecting postgresql to python'
import psycopg2
connection = psycopg2.connect(host="localhost",port="5432",database="master", user="postgres",password = "123456")