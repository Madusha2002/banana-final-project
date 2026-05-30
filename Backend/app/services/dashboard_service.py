from app.database import get_db

def get_dashboard_summary(user_id: int):
    db = get_db()
    cursor = db.cursor(dictionary=True)

    
    cursor.execute("""
        SELECT 
          COUNT(*) AS total,
          SUM(disease_name != 'Healthy_Banana_Leaf') AS diseased,
          SUM(disease_name = 'Healthy_Banana_Leaf') AS healthy
        FROM detections WHERE image_type='leaf'
    """)
    leaf = cursor.fetchone()

    
    cursor.execute("""
        SELECT 
          COUNT(*) AS total,
          SUM(disease_name != 'Healthy Banana') AS diseased,
          SUM(disease_name = 'Healthy Banana') AS healthy
        FROM detections WHERE image_type='fruit'
    """)
    fruit = cursor.fetchone()

   
    cursor.execute("""
        SELECT image_type, disease_name, confidence, image_path
        FROM detections
        WHERE user_id=%s
        ORDER BY created_at DESC
        LIMIT 1
    """, (user_id,))
    latest = cursor.fetchone()

   
    cursor.execute("""
        SELECT disease_name, COUNT(*) AS cnt
        FROM detections
        GROUP BY disease_name
        ORDER BY cnt DESC
        LIMIT 1
    """)
    common = cursor.fetchone()

    return {
        "leaf": leaf,
        "fruit": fruit,
        "latest_detection": latest,
        "most_common_disease": common["disease_name"] if common else None
    }
