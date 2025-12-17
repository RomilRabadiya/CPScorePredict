# Real-World Ranges for CP Dataset

## Column Value Ranges

| Column | Minimum | Maximum |
|--------|---------|---------|
| leetcode_easy | 0 | 800 |
| leetcode_medium | 0 | 600 |
| leetcode_hard | 0 | 300 |
| LeetcodeRating | 800 | 3000 |
| CodeChefRating | 800 | 3000 |
| CodeforcesRating | 800 | 3500 |
| CpScore | 500 | 3000 |

---

# Realistic Competitive Programming Segments

Each segment represents a distinct profile with typical behavior patterns, platform usage, and expected ATS (Applicant Tracking System) outcomes. These segments ensure logical data distribution and preserve monotonicity in the dataset.

---

### Segment 1: Absolute Beginner

**Profile:** Just started competitive programming with very low ratings, mostly solves easy problems, and has minimal contest exposure.

**ATS Outcome:** Very Low

**Statistics:**
- Easy problems: 0–50
- Medium problems: 0–20
- Hard problems: 0–5
- LeetCode rating: 800–1000
- CodeChef rating: NaN or 800–900
- Codeforces rating: NaN or 800–900
- CP Score: 500–750

**Number of Rows:** 700

---

### Segment 2: Casual Learner

**Profile:** Solves problems occasionally, focuses on easy problems with a few medium ones, and maintains ratings barely above minimum thresholds.

**ATS Outcome:** Low

**Statistics:**
- Easy problems: 30–120
- Medium problems: 10–40
- Hard problems: 0–10
- LeetCode rating: 900–1100
- CodeChef rating: 800–1000
- Codeforces rating: 800–1000
- CP Score: 650–900

**Number of Rows:** 600

---

### Segment 3: Easy-Problem Grinder

**Profile:** High volume of easy problem solves with almost no hard problems. Ratings don't grow significantly despite practice volume.

**ATS Outcome:** Low–Medium

**Warning:** Easy problem inflation must be capped to prevent misleading metrics.

**Statistics:**
- Easy problems: 400–800
- Medium problems: 50–150
- Hard problems: 0–10
- LeetCode rating: 900–1200
- CodeChef rating: 900–1200
- Codeforces rating: 900–1200
- CP Score: 800–1100 (CAPPED)

**Number of Rows:** 500

---

### Segment 4: Practice-Oriented Beginner

**Profile:** Shows discipline with increasing medium problem solves and slowly improving ratings across platforms.

**ATS Outcome:** Medium–Low

**Statistics:**
- Easy problems: 150–300
- Medium problems: 80–180
- Hard problems: 10–30
- LeetCode rating: 1000–1300
- CodeChef rating: 900–1200
- Codeforces rating: 900–1200
- CP Score: 900–1200

**Number of Rows:** 500

---

### Segment 5: Platform-Limited Learner

**Profile:** Active on only one platform with other platforms missing or minimal. Skills exist but exposure is limited to a single ecosystem.

**ATS Outcome:** Medium

**Statistics:**
- Easy problems: 200–400
- Medium problems: 100–250
- Hard problems: 20–60
- LeetCode rating: 1200–1600
- CodeChef rating: NaN
- Codeforces rating: NaN
- CP Score: 1000–1300

**Number of Rows:** 400

---

### Segment 6: Practice-Focused Intermediate

**Profile:** High volume across easy and medium problems with some hard problems. Shows average contest ratings with consistent practice habits.

**ATS Outcome:** Medium

**Statistics:**
- Easy problems: 300–600
- Medium problems: 200–350
- Hard problems: 40–100
- LeetCode rating: 1300–1600
- CodeChef rating: 1200–1500
- Codeforces rating: 1200–1500
- CP Score: 1200–1500

**Number of Rows:** 500

---

### Segment 7: Hard-Problem Explorer

**Profile:** Low total solve count but surprisingly high hard problem attempts. Still learning contest strategies and building speed.

**ATS Outcome:** Medium–High

**Statistics:**
- Easy problems: 80–200
- Medium problems: 80–200
- Hard problems: 80–150
- LeetCode rating: 1400–1800
- CodeChef rating: 1300–1700
- Codeforces rating: 1400–1800
- CP Score: 1400–1700

**Number of Rows:** 300

---

### Segment 8: Contest Beginner

**Profile:** Actively participates in contests with volatile ratings. Solves moderate problems across all difficulty levels.

**ATS Outcome:** Medium

**Statistics:**
- Easy problems: 120–250
- Medium problems: 100–200
- Hard problems: 30–80
- LeetCode rating: 1300–1600
- CodeChef rating: 1300–1600
- Codeforces rating: 1300–1600
- CP Score: 1200–1500

**Number of Rows:** 400

---

### Segment 9: Contest-Focused Intermediate

**Profile:** Moderate solve counts with strong contest presence. Regularly tackles hard problems in competitive settings.

**ATS Outcome:** High

**Statistics:**
- Easy problems: 150–300
- Medium problems: 150–300
- Hard problems: 80–150
- LeetCode rating: 1600–2000
- CodeChef rating: 1600–2000
- Codeforces rating: 1700–2100
- CP Score: 1600–1900

**Number of Rows:** 300

---

### Segment 10: Balanced Intermediate

**Profile:** Good solve distribution across all difficulty levels with stable ratings. Active on multiple platforms with consistent growth.

**ATS Outcome:** High

**Statistics:**
- Easy problems: 250–450
- Medium problems: 200–350
- Hard problems: 80–150
- LeetCode rating: 1600–2000
- CodeChef rating: 1600–2000
- Codeforces rating: 1600–2000
- CP Score: 1600–1900

**Number of Rows:** 500

---

### Segment 11: Rating-Oriented Specialist

**Profile:** High ratings on one or two platforms with fewer practice solves. Strong contest IQ but lower practice volume.

**ATS Outcome:** High

**Warning:** Risk of inconsistency between practice and contest performance.

**Statistics:**
- Easy problems: 80–200
- Medium problems: 80–200
- Hard problems: 30–80
- LeetCode rating: 1900–2300
- CodeChef rating: 1900–2300
- Codeforces rating: NaN or 1900–2300
- CP Score: 1700–2000

**Number of Rows:** 200

---

### Segment 12: Multi-Platform Performer

**Profile:** Active across all platforms with no weak areas. Shows consistent growth and well-rounded competitive programming skills.

**ATS Outcome:** Very High

**Statistics:**
- Easy problems: 300–500
- Medium problems: 250–400
- Hard problems: 120–200
- LeetCode rating: 1800–2300
- CodeChef rating: 1800–2300
- Codeforces rating: 1800–2300
- CP Score: 1900–2200

**Number of Rows:** 200

---

### Segment 13: Advanced Problem Solver

**Profile:** High volume of hard problems with medium to high ratings. Demonstrates deep algorithmic knowledge and problem-solving skills.

**ATS Outcome:** Very High

**Statistics:**
- Easy problems: 200–400
- Medium problems: 250–450
- Hard problems: 150–250
- LeetCode rating: 1800–2200
- CodeChef rating: 1700–2200
- Codeforces rating: 1800–2300
- CP Score: 2000–2300

**Number of Rows:** 200

---

### Segment 14: Contest Expert

**Profile:** High ratings across all platforms with combination of hard problem-solving ability and speed. Shows excellent rank consistency.

**ATS Outcome:** Excellent

**Statistics:**
- Easy problems: 300–500
- Medium problems: 300–500
- Hard problems: 150–250
- LeetCode rating: 2200–2700
- CodeChef rating: 2200–2700
- Codeforces rating: 2300–3000
- CP Score: 2300–2700

**Number of Rows:** 200

---

### Segment 15: Elite Competitive Programmer

**Profile:** Top-tier ratings with large hard problem count. Represents rare profiles in the top 1–2% of competitive programmers.

**ATS Outcome:** Top Tier / Direct Shortlist

**Statistics:**
- Easy problems: 400–800
- Medium problems: 350–600
- Hard problems: 200–300
- LeetCode rating: 2500–3000
- CodeChef rating: 2500–3000
- Codeforces rating: 2700–3500
- CP Score: 2600–3000

**Number of Rows:** 100

---

### Segment 16: Zero-Contest Practitioner

**Profile:** High solve counts across all difficulties but no contest ratings. Lacks competitive proof despite strong practice volume.

**ATS Outcome:** Medium

**Warning:** Absence of contest ratings may raise questions about performance under time pressure.

**Statistics:**
- Easy problems: 400–700
- Medium problems: 250–450
- Hard problems: 100–200
- LeetCode rating: NaN
- CodeChef rating: NaN
- Codeforces rating: NaN
- CP Score: 1300–1600

**Number of Rows:** 400

---

### Segment 17: Contest-Only Coder

**Profile:** High ratings with very low solve counts. Strong contest performance but low practice consistency.

**ATS Outcome:** Medium–High

**Warning:** Low practice volume may indicate narrow skill application or time constraints.

**Statistics:**
- Easy problems: 20–80
- Medium problems: 20–80
- Hard problems: 10–40
- LeetCode rating: 1800–2300
- CodeChef rating: 1800–2300
- Codeforces rating: 1900–2400
- CP Score: 1500–1800

**Number of Rows:** 300

---

### Segment 18: LeetCode-Only Specialist

**Profile:** Strong LeetCode solves and rating with other platforms missing or minimal. Focused preparation on a single platform.

**ATS Outcome:** Medium–High

**Statistics:**
- Easy problems: 300–600
- Medium problems: 250–450
- Hard problems: 100–200
- LeetCode rating: 1800–2300
- CodeChef rating: NaN
- Codeforces rating: NaN
- CP Score: 1600–1900

**Number of Rows:** 300

---

### Segment 19: Codeforces-Centric Coder

**Profile:** Strong Codeforces rating with average performance on other platforms. Deep expertise in Codeforces-style problems.

**ATS Outcome:** High

**Statistics:**
- Easy problems: 150–300
- Medium problems: 150–300
- Hard problems: 80–150
- LeetCode rating: 1300–1700
- CodeChef rating: 1300–1700
- Codeforces rating: 2000–2600
- CP Score: 1800–2100

**Number of Rows:** 200

---

### Segment 20: CodeChef-Focused Performer

**Profile:** High CodeChef rating with moderate performance on other platforms. Specializes in CodeChef contest formats and problem styles.

**ATS Outcome:** High

**Statistics:**
- Easy problems: 150–300
- Medium problems: 150–300
- Hard problems: 80–150
- LeetCode rating: 1300–1700
- CodeChef rating: 2000–2600
- Codeforces rating: 1300–1700
- CP Score: 1800–2100

**Number of Rows:** 200

---

### Segment 21: Inconsistent Performer

**Profile:** High variance across metrics with some areas strong and others weak. Performance is unpredictable and difficult to assess.

**ATS Outcome:** Medium

**Warning:** Unpredictable performance patterns may indicate unstable skill development or external factors.

**Statistics:**
- Easy problems: 50–600
- Medium problems: 30–400
- Hard problems: 0–200
- LeetCode rating: 1000–2200
- CodeChef rating: 1000–2200
- Codeforces rating: 1000–2200
- CP Score: 1200–1700

**Number of Rows:** 400

---

### Segment 22: Late Bloomer

**Profile:** Low early statistics with recent rapid improvement. Shows strong growth trajectory and learning acceleration.

**ATS Outcome:** High

**Note:** Growth-based assessment favors this profile despite modest historical data.

**Statistics:**
- Easy problems: 200–350
- Medium problems: 200–350
- Hard problems: 100–200
- LeetCode rating: 1600–2100
- CodeChef rating: 1500–2100
- Codeforces rating: 1500–2100
- CP Score: 1700–2000

**Number of Rows:** 150

---

### Segment 23: Burnout Profile

**Profile:** High historical solve counts with stagnant ratings. Shows declining trends or plateau in skill development.

**ATS Outcome:** Medium–High

**Warning:** Declining trend may indicate loss of motivation or competitive engagement.

**Statistics:**
- Easy problems: 500–800
- Medium problems: 300–500
- Hard problems: 100–200
- LeetCode rating: 1400–1700
- CodeChef rating: 1400–1700
- Codeforces rating: 1400–1700
- CP Score: 1500–1800

**Number of Rows:** 150

---

### Segment 24: Academic-Style Problem Solver

**Profile:** Low contest ratings with high hard-problem ratio. Prioritizes depth and understanding over speed.

**ATS Outcome:** High

**Strength:** Depth over speed indicates strong analytical and problem-solving capabilities.

**Statistics:**
- Easy problems: 100–200
- Medium problems: 200–350
- Hard problems: 150–250
- LeetCode rating: 1400–1800
- CodeChef rating: 1300–1800
- Codeforces rating: 1400–1800
- CP Score: 1700–2100

**Number of Rows:** 150

---

### Segment 25: Speed-Focused Contestant

**Profile:** Medium solve counts with strong contest speed. Excels at solving problems quickly under time pressure.

**ATS Outcome:** High

**Warning:** May struggle with very hard problems that require deep analysis.

**Statistics:**
- Easy problems: 150–300
- Medium problems: 150–250
- Hard problems: 40–100
- LeetCode rating: 1800–2200
- CodeChef rating: 1800–2200
- Codeforces rating: 1900–2300
- CP Score: 1700–2000

**Number of Rows:** 200

---

### Segment 26: One-Platform Topper

**Profile:** Extremely strong performance on one platform only with others missing or minimal.

**ATS Outcome:** High

**Warning:** Risk of over-specialization in one platform's problem style and format.

**Statistics:**
- Easy problems: 200–400
- Medium problems: 200–400
- Hard problems: 100–200
- LeetCode rating: 2200–2700
- CodeChef rating: NaN
- Codeforces rating: NaN
- CP Score: 1800–2200

**Number of Rows:** 100

---

### Segment 27: Consistent Mid-Tier Performer

**Profile:** Never reaches top tier but never weak. Shows stable performance across time and platforms.

**ATS Outcome:** High

**Strength:** Very reliable hire with predictable performance and steady capabilities.

**Statistics:**
- Easy problems: 200–350
- Medium problems: 200–350
- Hard problems: 80–150
- LeetCode rating: 1500–1800
- CodeChef rating: 1500–1800
- Codeforces rating: 1500–1800
- CP Score: 1600–1900

**Number of Rows:** 400

---

### Segment 28: Risk-Taker Solver

**Profile:** Attempts many hard problems with relatively low success rate. Shows ambition but high performance variance.

**ATS Outcome:** Medium–High

**Warning:** High variance in problem-solving success across different difficulty levels.

**Statistics:**
- Easy problems: 80–200
- Medium problems: 80–200
- Hard problems: 150–300
- LeetCode rating: 1500–2000
- CodeChef rating: 1500–2000
- Codeforces rating: 1600–2100
- CP Score: 1600–2000

**Number of Rows:** 100

---

### Segment 29: Placement-Oriented Coder

**Profile:** Focuses on interview-relevant problems with average ratings but strong placement outcomes.

**ATS Outcome:** High

**Statistics:**
- Easy problems: 150–300
- Medium problems: 200–350
- Hard problems: 80–150
- LeetCode rating: 1500–1900
- CodeChef rating: 1500–1900
- Codeforces rating: 1500–1900
- CP Score: 1700–2000

**Number of Rows:** 400

---

### Segment 30: Peer-Dominant Top Performer

**Profile:** Always ranks at the top within their batch or peer group. Strong relative percentile even if absolute statistics aren't extreme.

**ATS Outcome:** Elite

**Statistics:**
- Easy problems: 300–500
- Medium problems: 300–500
- Hard problems: 150–250
- LeetCode rating: 2300–3000
- CodeChef rating: 2300–3000
- Codeforces rating: 2500–3500
- CP Score: 2500–3000

**Number of Rows:** 100

---

## Summary

**Total Dataset Size:** 8,950 rows

This distribution creates a realistic representation of competitive programming skill levels in academic and professional contexts, with appropriate representation across all performance tiers.