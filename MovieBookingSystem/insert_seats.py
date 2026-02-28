from db_config import get_connection

def generate_seats_for_all_shows():
    conn = get_connection()
    cursor = conn.cursor()

    rows = ['A', 'B', 'C', 'D', 'E']  # 5 rows
    cols = 10                        # 10 columns
    total_inserted = 0

    cursor.execute("SELECT show_id FROM Shows")
    show_ids = cursor.fetchall()

    for (show_id,) in show_ids:
        for row in rows:
            for col in range(1, cols + 1):
                label = f"{row}{col}"
                cursor.execute(
                    "INSERT INTO Seats (show_id, seat_label) VALUES (%s, %s)",
                    (show_id, label)
                )
                total_inserted += 1

    conn.commit()
    conn.close()
    print(f"✅ Inserted {total_inserted} seats for {len(show_ids)} shows.")

if __name__ == '__main__':
    generate_seats_for_all_shows()
