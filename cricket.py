import sqlite3
import pandas as pd

conn = sqlite3.connect('cricket.db')
cursor = conn.cursor()

cursor.executescript("""
DROP TABLE IF EXISTS team;
DROP TABLE IF EXISTS match;
DROP TABLE IF EXISTS player;

CREATE TABLE team(
teamid INTEGER PRIMARYKEY,
teamname TEXT);

CREATE TABLE match(
matchid INTEGER PRIMARYKEY,
seasonid INTEGER
matchwinner INTEGER
winmargin INTEGER);

CREATE TABLE player(
matchid INTEGER,
playerid INTEGER);

insert into team values
(1,'Chennai Super Kings'),(2,'Delhi Capitals'),
(3,'Deccan Chargers'),(4,'Delhi Daredevils'),
(5,'Mumbai Indians'),(6,'Kolkata Knight Riders'),
(7,'Rajasthan Royals'),(8,'Kings XI Punjab');

insert into match values
(1,7,5,35),(2,7,5,22),(3,8,5,45),(4,8,5,8),
(5,8,1,67),(6,8,6,19),(7,9,5,33),(8,9,1,28),
(9,9,5,12),(10,9,6,55),(11,9,3,38),(12,9,7,4);

insert into player values
(1,101),(1,102),(2,103),(3,101),(4,104),(5,102);
""")
conn.commit()
print("data base is ready")

table  = pd.read_sql("""SELECT * FROM sqlite_master WHERE type = 'table';""",conn)
print(table)

teams = pd.read_sql("""SELECT * FROM team ;""",conn)
print(teams)

team_names = pd.read_sql("""SELECT teamnames FROM team ;""",conn)
print(team_names)

matchs = pd.read_sql("""SELECT * FROM match WHERE matchwinner == 7 ;""",conn)
print(matchs)

winmargin = pd.read_sql("""SELECT MIN(winmargin),MAX(winmargin) FROM match ;""",conn)
print(winmargin)