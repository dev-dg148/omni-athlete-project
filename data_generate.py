import pandas as pd
import random
from datetime import datetime, timedelta

def generate_omni_athlete_data(days=1000):
    print(f"Generating simplified training data for {days} days...")
    
    
    activities = [
        "Strength & Power (DL/Bench/Squats)",
        "Arm Wrestling (Table/Tendon)",
        "Muscle Hypertrophy (Bodybuilding/Dumbbell)",
        "Combat & Sparring (MMA/Boxing/BJJ)",
        "Hard Conditioning (Shin/Knuckle/Bag)",
        "Sports & Endurance (Cricket/Football/Run)",
        "Active Recovery (Mobility/Walk)"
    ]
    
    data = []
    start_date = datetime.now() - timedelta(days=days)
    
    consecutive_heavy_days = 0
    consecutive_impact_days = 0

    for i in range(days):
        current_date = start_date + timedelta(days=i)
        
        
        activity = random.choice(activities)
        
    
        if activity == "Active Recovery (Mobility/Walk)":
            duration = random.randint(20, 45)
            rpe = random.randint(1, 4)
            impact_strain = 0
            consecutive_heavy_days = max(0, consecutive_heavy_days - 1)
            consecutive_impact_days = 0
            
        elif activity == "Strength & Power (DL/Bench/Squats)": 
            duration = random.randint(45, 90)
            rpe = random.randint(7, 10)
            impact_strain = 3 
            consecutive_heavy_days += 1
            consecutive_impact_days = max(0, consecutive_impact_days - 1)

        elif activity == "Arm Wrestling (Table/Tendon)":
            duration = random.randint(45, 90)
            rpe = random.randint(8, 10)
            impact_strain = 9 
            consecutive_heavy_days += 1
            consecutive_impact_days += 1
            
        elif activity == "Muscle Hypertrophy (Bodybuilding/Dumbbell)":
            duration = random.randint(60, 100)
            rpe = random.randint(6, 8)
            impact_strain = 1 
            consecutive_heavy_days += 0.5 
            
        elif activity == "Hard Conditioning (Shin/Knuckle/Bag)":
            duration = random.randint(30, 60)
            rpe = random.randint(7, 9)
            impact_strain = 10 
            consecutive_heavy_days += 1
            consecutive_impact_days += 1
            
        elif activity == "Sports & Endurance (Cricket/Football/Run)":
            duration = random.randint(60, 120) 
            rpe = random.randint(5, 9)
            impact_strain = 5 
            consecutive_heavy_days += 0.5
            consecutive_impact_days += 0.5
            
        else: # Combat & Sparring (MMA/Boxing/BJJ)
            duration = random.randint(60, 120)
            rpe = random.randint(7, 10)
            impact_strain = 7 
            consecutive_heavy_days += 1
            consecutive_impact_days += 1

        daily_load = duration * rpe
        risk_zone = 0 
        
        if consecutive_heavy_days >= 4 or consecutive_impact_days >= 3:
            risk_zone = 2 
        elif consecutive_heavy_days >= 2.5 or (rpe >= 8 and impact_strain >= 6):
            risk_zone = 1 
        elif rpe <= 4:
            risk_zone = 0 
            
        if random.random() < 0.05: 
            risk_zone = min(2, risk_zone + 1)
            
        data.append({
            "Date": current_date.strftime("%Y-%m-%d"),
            "Activity_Type": activity,
            "Duration_mins": duration,
            "RPE": rpe,
            "Impact_Strain": impact_strain,
            "Daily_Load": daily_load,
            "Risk_Zone": risk_zone
        })

    df = pd.DataFrame(data)
    filename = "omni_athlete_dataset.csv"
    df.to_csv(filename, index=False)
    print(f"Success! Final Dataset saved as '{filename}' with {len(df)} records.")
    return df

if __name__ == "__main__":
    generate_omni_athlete_data(1000)