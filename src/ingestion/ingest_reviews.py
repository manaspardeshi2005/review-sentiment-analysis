


import sqlite3
import json
conn=sqlite3.connect("database/reviews.db")
cursor=conn.cursor()

cursor.execute(""" 
CREATE TABLE IF NOT EXISTS reviews (
    review_id TEXT PRIMARY KEY,
    text TEXT,
    stars INTEGER,
    date TEXT,
    useful INTEGER,
    funny INTEGER,
    cool INTEGER)
""")


filepath="data/raw/yelp_dataset/yelp_academic_dataset_review.json"
with open(filepath,"r",encoding="utf-8") as file:
    i=0
    for line in file:
        
        review=json.loads(line)
        cursor.execute(
            "INSERT OR IGNORE INTO reviews VALUES(?,?,?,?,?,?,?)",
            (

                review["review_id"],
                review["text"],
                review["stars"],
                review["date"],
                review["useful"],
                review["funny"],
                review["cool"]
            )
        )
        
        i+=1
        if i>=5000:
            break
conn.commit()
conn.close()        