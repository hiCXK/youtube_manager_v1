import sqlite3

conn = sqlite3.connect('youtube_videos.db')

cur = conn.cursor()

cur.execute('''            
    CREATE TABLE IF NOT EXISTS videos (
        id INTEGER PRIMARY KEY,
        name TEXT NOT NULL,
        time TEXT NOT NULL
    )
''')

def list_videos():
    cur.execute("SELECT * FROM videos")
    for row in cur.fetchall():
        print(row)
    
def add_video(name, time):
    cur.execute("INSERT INTO videos (name, time) VALUES (?, ?)", (name, time))
    conn.commit()
    
def update_video(video_id, new_name, time):
    cur.execute("UPDATE videos SET name = ?, time = ? WHERE id = ?", (new_name, time, video_id))
    conn.commit()
    print("Video updated!")

def delete_video(video_id):
    cur.execute("DELETE FROM videos WHERE id = ?", (video_id,))
    conn.commit()

def main():
    while True:
        print("\n Youtube manager app with database")
        print("1. List videos")
        print("2. Add videos")
        print("3. Update videos")
        print("4. Delete videos")
        print("5. Exit")
        choice = input("Enter your choice: ")
        
        match choice:
            case '1':
                list_videos()
            case '2':
                name = input("Enter video name: ")
                time = input("Enter video time: ")
                add_video(name, time)
            case '3':
                video_id = input("Enter video ID to update: ")
                name = input("Enter new video name: ")
                time = input("Enter new video time: ")
                update_video(video_id, name, time)
            case '4':
                video_id = input("Enter video ID to delete: ")
                delete_video(video_id)
            case '5':
                break
            case _:
                print("Invalid Choice")
                
    conn.close()
        
                
if __name__ == "__main__":
    main()
