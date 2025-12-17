import pandas as pd
import numpy as np
import random

def rint(a, b):
    return random.randint(a, b)

def rfloat(a, b):
    return round(random.uniform(a, b), 2)

def maybe_nan(val, prob):
    return np.nan if random.random() < prob else val

def generate_segment(
    rows,
    easy, medium, hard,
    lc, cc, cf,
    cp,
    cc_nan=0.0,
    cf_nan=0.0,
    lc_nan=0.0
):
    data = []
    for _ in range(rows):
        data.append({
            "leetcode_easy": rint(*easy),
            "leetcode_medium": rint(*medium),
            "leetcode_hard": rint(*hard),
            "LeetcodeRating": maybe_nan(rint(*lc), lc_nan) if lc else np.nan,
            "CodeChefRating": maybe_nan(rint(*cc), cc_nan) if cc else np.nan,
            "CodeforcesRating": maybe_nan(rint(*cf), cf_nan) if cf else np.nan,
            "CpScore": rfloat(*cp)
        })
    return pd.DataFrame(data)




dfs = []

# -------- SEGMENTS 1–5 --------
dfs.append(generate_segment(700,(0,50),(0,20),(0,5),(800,1000),(800,900),(800,900),(500,750),0.6,0.6))
dfs.append(generate_segment(600,(30,120),(10,40),(0,10),(900,1100),(800,1000),(800,1000),(650,900)))
dfs.append(generate_segment(500,(400,800),(50,150),(0,10),(900,1200),(900,1200),(900,1200),(800,1100)))
dfs.append(generate_segment(500,(150,300),(80,180),(10,30),(1000,1300),(900,1200),(900,1200),(900,1200)))
dfs.append(generate_segment(400,(200,400),(100,250),(20,60),(1200,1600),None,None,(1000,1300)))

# -------- SEGMENTS 6–10 --------
dfs.append(generate_segment(500,(300,600),(200,350),(40,100),(1300,1600),(1200,1500),(1200,1500),(1200,1500)))
dfs.append(generate_segment(300,(80,200),(80,200),(80,150),(1400,1800),(1300,1700),(1400,1800),(1400,1700)))
dfs.append(generate_segment(400,(120,250),(100,200),(30,80),(1300,1600),(1300,1600),(1300,1600),(1200,1500)))
dfs.append(generate_segment(300,(150,300),(150,300),(80,150),(1600,2000),(1600,2000),(1700,2100),(1600,1900)))
dfs.append(generate_segment(500,(250,450),(200,350),(80,150),(1600,2000),(1600,2000),(1600,2000),(1600,1900)))

# -------- SEGMENTS 11–15 --------
dfs.append(generate_segment(200,(80,200),(80,200),(30,80),(1900,2300),(1900,2300),(1900,2300),(1700,2000),0,0.5))
dfs.append(generate_segment(200,(300,500),(250,400),(120,200),(1800,2300),(1800,2300),(1800,2300),(1900,2200)))
dfs.append(generate_segment(200,(200,400),(250,450),(150,250),(1800,2200),(1700,2200),(1800,2300),(2000,2300)))
dfs.append(generate_segment(200,(300,500),(300,500),(150,250),(2200,2700),(2200,2700),(2300,3000),(2300,2700)))
dfs.append(generate_segment(100,(400,800),(350,600),(200,300),(2500,3000),(2500,3000),(2700,3500),(2600,3000)))

# -------- SEGMENTS 16–20 --------
dfs.append(generate_segment(400,(400,700),(250,450),(100,200),None,None,None,(1300,1600)))
dfs.append(generate_segment(300,(20,80),(20,80),(10,40),(1800,2300),(1800,2300),(1900,2400),(1500,1800)))
dfs.append(generate_segment(300,(300,600),(250,450),(100,200),(1800,2300),None,None,(1600,1900)))
dfs.append(generate_segment(200,(150,300),(150,300),(80,150),(1300,1700),(1300,1700),(2000,2600),(1800,2100)))
dfs.append(generate_segment(200,(150,300),(150,300),(80,150),(1300,1700),(2000,2600),(1300,1700),(1800,2100)))

# -------- SEGMENTS 21–25 --------
dfs.append(generate_segment(400,(50,600),(30,400),(0,200),(1000,2200),(1000,2200),(1000,2200),(1200,1700)))
dfs.append(generate_segment(150,(200,350),(200,350),(100,200),(1600,2100),(1500,2100),(1500,2100),(1700,2000)))
dfs.append(generate_segment(150,(500,800),(300,500),(100,200),(1400,1700),(1400,1700),(1400,1700),(1500,1800)))
dfs.append(generate_segment(150,(100,200),(200,350),(150,250),(1400,1800),(1300,1800),(1400,1800),(1700,2100)))
dfs.append(generate_segment(200,(150,300),(150,250),(40,100),(1800,2200),(1800,2200),(1900,2300),(1700,2000)))

# -------- SEGMENTS 26–30 --------
dfs.append(generate_segment(100,(200,400),(200,400),(100,200),(2200,2700),None,None,(1800,2200)))
dfs.append(generate_segment(400,(200,350),(200,350),(80,150),(1500,1800),(1500,1800),(1500,1800),(1600,1900)))
dfs.append(generate_segment(100,(80,200),(80,200),(150,300),(1500,2000),(1500,2000),(1600,2100),(1600,2000)))
dfs.append(generate_segment(400,(150,300),(200,350),(80,150),(1500,1900),(1500,1900),(1500,1900),(1700,2000)))
dfs.append(generate_segment(100,(300,500),(300,500),(150,250),(2300,3000),(2300,3000),(2500,3500),(2500,3000)))

# -------- FINAL DATASET --------
final_df = pd.concat(dfs, ignore_index=True)
final_df = final_df.sample(frac=1, random_state=42).reset_index(drop=True)

final_df.to_csv("cp_dataset.csv", index=False)

print("Dataset created:", final_df.shape)
print(final_df.head())