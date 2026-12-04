"""Reference Starter Program: Full-Body 2x Strength + Polarized Cardio.

Uses the existing longevity/40+ label and hip-selection constraints; no FAI safety guarantee.
Capped at 60 minutes per session with a >=48-hour recovery buffer
before high-intensity cardio intervals.
"""

PROGRAM_METADATA = {
    "writing_standard": "ASD-STE100",
    "general_notes": (
        "BLUF: Exact exercises, sets, reps, RPE, warmups, rests, and cardio doses are coaching choices.\n"
        "Grgic et al. 2022 supports non-failure training.\n"
        "Accessories do not need failure.\n"
        "Currier et al. 2026 covers healthy-adult resistance training, not exercise-specific injury protection.\n"
        "The 48-hour buffer is a planning choice, not a recovery guarantee.\n\n"
        "BLUF: Program labels do not establish clinical clearance or individual physiology.\n"
        "Age and reported sex stay unknown unless you supply explicit metadata.\n"
        "Titles and joint labels do not clear you for any exercise."
    ),
    "title": "Full-Body 2x — Strength + Polarized Cardio",
    "version": "1.0.0",
    "target_demographic": "Longevity & Master Lifters (40+)",
    "session_time_cap_minutes": 60,
    "min_recovery_buffer_hours": 48,
    "description": (
        "BLUF: Do two full-body strength sessions and four cycling sessions each week.\n"
        "Lift on Tuesday and Sunday.\n"
        "Ride Zone 2 on Monday, Wednesday, and Saturday.\n"
        "Do VO2 Max 5x3 intervals on Friday."
    ),
}

ROUTINES = [
    {
        "name": "Full-Body A — Squat / Bench / Pull",
        "day_key": "Tuesday",
        "notes": (
            "BLUF: Keep heavy lifts at RPE 8; failure is optional on accessories.\n"
            "All doses below are coaching choices.\n"
            "Squat: do 1 top set of 3 at RPE 8, then 2 back-off sets of 5 at 90%.\n"
            "Bench: do 1 top set of 3 at RPE 8, then 2 back-off sets of 5 at 90%.\n"
            "Pull-Up: do 3 x 6 at RPE 8.\n"
            "Hip Abduction and Pallof: stop at 0-1 RIR.\n"
            "Failure is optional."
        ),
        "exercises": [
            {
                "name": "Box Squat (Barbell)",
                "compound": True,
                "warmup_reps": [5, 5, 3],
                "work_sets": 3,
                "reps": "3-5",
                "rpe": 8,
                "rest_seconds": 120,
                "muscle_groups": ["quads", "glutes"],
                "evidence_citation": "Grgic et al. 2022 (failure is not required; exact RPE and dose are coaching choices)",
            },
            {
                "name": "Bench Press (Barbell)",
                "compound": True,
                "warmup_reps": [5, 5, 3],
                "work_sets": 3,
                "reps": "3-5",
                "rpe": 8,
                "rest_seconds": 120,
                "muscle_groups": ["chest", "triceps", "front_delts"],
                "evidence_citation": "Grgic et al. 2022 (failure is not required; exact RPE and dose are coaching choices)",
            },
            {
                "name": "Pull Up (Weighted)",
                "compound": True,
                "warmup_reps": [5, 5, 3],
                "work_sets": 3,
                "reps": "6",
                "rpe": 8,
                "rest_seconds": 120,
                "muscle_groups": ["lats", "biceps", "upper_back"],
                "evidence_citation": "Currier et al. 2026 (healthy-adult resistance training; this exercise and dose are coaching choices)",
            },
            {
                "name": "Hip Abduction (Machine)",
                "compound": False,
                "warmup_reps": None,
                "work_sets": 3,
                "reps": "15-20",
                "rpe": 10,
                "rest_seconds": 60,
                "muscle_groups": ["glutes"],
                "evidence_citation": "Grgic et al. 2022 (failure is not required; exact RPE and dose are coaching choices)",
            },
            {
                "name": "Pallof Press (Band)",
                "compound": False,
                "warmup_reps": None,
                "work_sets": 3,
                "reps": "10-12",
                "rpe": 9,
                "rest_seconds": 45,
                "muscle_groups": ["core"],
                "evidence_citation": "McGill 2010 (general trunk guidance; this exercise and dose are coaching choices, not injury protection)",
            },
        ],
    },
    {
        "name": "Full-Body B — Hinge / Press / Unilateral / Row",
        "day_key": "Sunday",
        "notes": (
            "BLUF: Keep heavy lifts at RPE 8; failure is optional on accessories.\n"
            "All doses below are coaching choices.\n"
            "Trap Bar Deadlift: do 1 top set of 3 at RPE 8, then 2 back-off sets of 5 at 90%.\n"
            "Overhead Press: do 3 x 5 at RPE 8.\n"
            "Dumbbell Step Up: do 3 x 8 per side at RPE 8.\n"
            "Seated Cable Row: do 3 x 10-12 at RPE 8.\n"
            "Face Pull: stop at RPE 10 maximum; failure is optional."
        ),
        "exercises": [
            {
                "name": "Deadlift (Trap Bar - High Handles)",
                "compound": True,
                "warmup_reps": [5, 5, 3],
                "work_sets": 3,
                "reps": "3-5",
                "rpe": 8,
                "rest_seconds": 120,
                "muscle_groups": ["hamstrings", "glutes", "lower_back"],
                "evidence_citation": "Grgic et al. 2022 (failure is not required; exact RPE and dose are coaching choices)",
            },
            {
                "name": "Overhead Press (Barbell)",
                "compound": True,
                "warmup_reps": [5, 5, 3],
                "work_sets": 3,
                "reps": "5",
                "rpe": 8,
                "rest_seconds": 120,
                "muscle_groups": ["shoulders", "triceps", "upper_chest"],
                "evidence_citation": "Grgic et al. 2022 (failure is not required; exact RPE and dose are coaching choices)",
            },
            {
                "name": "Dumbbell Step Up",
                "compound": True,
                "warmup_reps": [5, 5, 3],
                "work_sets": 3,
                "reps": "8 per side",
                "rpe": 8,
                "rest_seconds": 105,
                "muscle_groups": ["quads", "glutes"],
                "evidence_citation": "Currier et al. 2026 (healthy-adult resistance training; this exercise and dose are coaching choices)",
            },
            {
                "name": "Seated Cable Row - V Grip",
                "compound": False,
                "warmup_reps": None,
                "work_sets": 3,
                "reps": "10-12",
                "rpe": 8,
                "rest_seconds": 60,
                "muscle_groups": ["upper_back", "lats", "biceps"],
                "evidence_citation": "Currier et al. 2026 (healthy-adult resistance training; this exercise and dose are coaching choices)",
            },
            {
                "name": "Face Pull (Cable)",
                "compound": False,
                "warmup_reps": None,
                "work_sets": 3,
                "reps": "15-20",
                "rpe": 10,
                "rest_seconds": 45,
                "muscle_groups": ["rear_delts", "rotator_cuff"],
                "evidence_citation": "Grgic et al. 2022 (failure is not required; exact RPE and dose are coaching choices)",
            },
        ],
    },
]

CARDIO_SCHEDULE = [
    {
        "day": "Monday",
        "modality": "Stationary Bike",
        "type": "Zone 2",
        "duration_minutes": 60,
        "notes": "BLUF: Ride at an easy conversational pace for 60 minutes.",
        "evidence_citation": "Seiler 2010 (endurance-athlete intensity context; this easy dose is a coaching choice, not proven recovery)",
    },
    {
        "day": "Wednesday",
        "modality": "Stationary Bike",
        "type": "Zone 2",
        "duration_minutes": 45,
        "notes": "BLUF: Ride at an easy conversational pace for 45 minutes.",
        "evidence_citation": "Seiler 2010 (endurance-athlete intensity context; this easy dose is a coaching choice, not proven recovery)",
    },
    {
        "day": "Friday",
        "modality": "Stationary Bike",
        "type": "VO2 Max 5x3",
        "duration_minutes": 40,
        "notes": (
            "BLUF: Do five 3-minute hard intervals with easy recovery between intervals.\n"
            "Include warmup and cooldown inside the 40-minute session."
        ),
        "evidence_citation": "Milanović et al. 2015, Schumann et al. 2021",
    },
    {
        "day": "Saturday",
        "modality": "Stationary Bike",
        "type": "Zone 2",
        "duration_minutes": 45,
        "notes": "BLUF: Ride at an easy conversational pace for 45 minutes.",
        "evidence_citation": "Seiler 2010 (endurance-athlete intensity context; this easy dose is a coaching choice, not proven recovery)",
    },
]
