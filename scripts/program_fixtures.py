"""Neutral synthetic program fixtures for unit and regression tests."""
from __future__ import annotations

import copy
from pathlib import Path
from typing import Any


def make_ste_program() -> dict[str, Any]:
    """Return a neutral 2-day program opting into ASD-STE100 + BLUF."""
    return {
        "PROGRAM_METADATA": {
            "title": "Full-Body 2x — General Strength & Conditioning",
            "version": "1.0.0",
            "target_demographic": "General Strength & Conditioning",
            "session_time_cap_minutes": 60,
            "min_recovery_buffer_hours": 48,
            "writing_standard": "ASD-STE100",
            "description": (
                "BLUF: Do two full-body strength sessions and three cycling sessions each week.\n"
                "Lift on Monday and Friday at 07:00.\n"
                "Ride Zone 2 on Tuesday and Sunday.\n"
                "Do VO2 Max 4x4 intervals on Wednesday."
            ),
            "general_notes": (
                "BLUF: Warm up before heavy lifts.\n"
                "Keep good form on every set.\n"
                "Do three warmup sets on heavy compounds.\n"
                "Stop heavy lifts at RPE 8.\n"
                "Failure is optional on accessory lifts."
            ),
        },
        "ROUTINES": [
            {
                "name": "Monday — Full Body A",
                "day_key": "Monday",
                "start_time": "07:00",
                "notes": (
                    "BLUF: Stop heavy compounds at RPE 8.\n"
                    "Take two minutes of rest on compounds.\n"
                    "Failure is optional on accessories."
                ),
                "details": (
                    "BLUF: Exact warmup ramps and rest intervals are coaching choices.\n"
                    "Grgic et al. 2022 shows failure is not necessary for strength gains.\n"
                    "Currier et al. 2026 supports multi-joint adult resistance training."
                ),
                "exercises": [
                    {
                        "name": "Squat (Barbell)",
                        "compound": True,
                        "warmup_reps": [5, 5, 3],
                        "work_sets": 3,
                        "reps": "5",
                        "rpe": 8,
                        "rest_seconds": 120,
                        "muscle_groups": ["quadriceps", "glutes"],
                        "notes": "Brace trunk and control descent.",
                        "evidence_citation": (
                            "Grgic et al. 2022 (non-failure strength); "
                            "Currier et al. 2026 (adult strength programming)"
                        ),
                    },
                    {
                        "name": "Bench Press (Barbell)",
                        "compound": True,
                        "warmup_reps": [5, 5, 3],
                        "work_sets": 3,
                        "reps": "5-8",
                        "rpe": 8,
                        "rest_seconds": 120,
                        "muscle_groups": ["chest", "triceps", "shoulders"],
                        "notes": "Touch chest with control.",
                        "evidence_citation": "Grgic et al. 2022 (submaximal effort)",
                    },
                    {
                        "name": "Lat Pulldown (Cable)",
                        "compound": True,
                        "warmup_reps": [5, 5, 3],
                        "work_sets": 3,
                        "reps": "8-10",
                        "rpe": 8,
                        "rest_seconds": 90,
                        "muscle_groups": ["lats", "upper_back", "biceps"],
                        "notes": "Pull bar to upper chest.",
                        "evidence_citation": "Currier et al. 2026 (vertical pull)",
                    },
                    {
                        "name": "Seated Leg Curl (Machine)",
                        "compound": False,
                        "warmup_reps": None,
                        "work_sets": 3,
                        "reps": "10-12",
                        "rpe": 9,
                        "rest_seconds": 60,
                        "muscle_groups": ["hamstrings"],
                        "notes": "Control the return phase.",
                        "evidence_citation": "Grgic et al. 2022 (optional failure)",
                    },
                    {
                        "name": "Plank",
                        "compound": False,
                        "warmup_reps": None,
                        "work_sets": 3,
                        "reps": "45s",
                        "rpe": 8,
                        "rest_seconds": 45,
                        "muscle_groups": ["abdominals"],
                        "notes": "Keep ribs and pelvis level.",
                        "evidence_citation": "McGill 2010 (trunk stability)",
                    },
                ],
            },
            {
                "name": "Friday — Full Body B",
                "day_key": "Friday",
                "start_time": "07:00",
                "notes": (
                    "BLUF: Keep heavy lifts at RPE 8.\n"
                    "Record both sides as one set on lunges.\n"
                    "Keep a neutral spine on hinge sets."
                ),
                "details": (
                    "BLUF: Exact rep ranges and rests are coaching choices.\n"
                    "Unilateral lunges count both sides inside one logged set."
                ),
                "exercises": [
                    {
                        "name": "Romanian Deadlift (Barbell)",
                        "compound": True,
                        "warmup_reps": [5, 5, 3],
                        "work_sets": 3,
                        "reps": "6-8",
                        "rpe": 8,
                        "rest_seconds": 120,
                        "muscle_groups": ["hamstrings", "glutes"],
                        "notes": "Hinge hips back with neutral spine.",
                        "evidence_citation": "Currier et al. 2026 (posterior hinge)",
                    },
                    {
                        "name": "Overhead Press (Barbell)",
                        "compound": True,
                        "warmup_reps": [5, 5, 3],
                        "work_sets": 3,
                        "reps": "5-8",
                        "rpe": 8,
                        "rest_seconds": 120,
                        "muscle_groups": ["shoulders", "triceps"],
                        "notes": "Press bar straight overhead.",
                        "evidence_citation": "Grgic et al. 2022 (non-failure pressing)",
                    },
                    {
                        "name": "Lunge (Dumbbell)",
                        "compound": False,
                        "warmup_reps": None,
                        "work_sets": 3,
                        "reps": "8 per side",
                        "rpe": 8,
                        "rest_seconds": 90,
                        "muscle_groups": ["quadriceps", "glutes"],
                        "notes": "Keep knee aligned over toes.",
                        "evidence_citation": "Currier et al. 2026 (unilateral lower)",
                    },
                    {
                        "name": "Seated Cable Row - V Grip (Cable)",
                        "compound": False,
                        "warmup_reps": None,
                        "work_sets": 3,
                        "reps": "10-12",
                        "rpe": 9,
                        "rest_seconds": 75,
                        "muscle_groups": ["upper_back", "lats", "biceps"],
                        "notes": "Squeeze shoulder blades at chest.",
                        "evidence_citation": "Andersen et al. 2017 (horizontal row)",
                    },
                    {
                        "name": "Face Pull",
                        "compound": False,
                        "warmup_reps": None,
                        "work_sets": 3,
                        "reps": "12-15",
                        "rpe": 9,
                        "rest_seconds": 60,
                        "muscle_groups": ["shoulders", "biceps"],
                        "notes": "Pull rope toward forehead.",
                        "evidence_citation": "Grgic et al. 2022 (accessory effort)",
                    },
                ],
            },
        ],
        "CARDIO_SCHEDULE": [
            {
                "day": "Tuesday",
                "start_time": "07:00",
                "modality": "Stationary Bike",
                "type": "Zone 2",
                "duration_minutes": 45,
                "notes": "BLUF: Ride 45 minutes at an easy conversational pace.",
                "details": (
                    "BLUF: Easy ride duration is a coaching choice.\n"
                    "Seiler 2010 describes polarized aerobic base distribution in endurance athletes."
                ),
                "evidence_citation": "Seiler 2010 (polarized aerobic base)",
            },
            {
                "day": "Wednesday",
                "start_time": "07:00",
                "modality": "Stationary Bike",
                "type": "VO2 Max 4x4",
                "duration_minutes": 40,
                "notes": "BLUF: Warm up 10 minutes, do four hard 4-minute intervals, and cool down.",
                "details": (
                    "BLUF: The schedule leaves 48 hours between heavy leg sessions.\n"
                    "Milanović et al. 2015 supports interval workouts.\n"
                    "Schumann et al. 2022 reviews concurrent strength and aerobic training."
                ),
                "evidence_citation": (
                    "Milanović et al. 2015 (VO2 max intervals); "
                    "Schumann et al. 2022 (concurrent training)"
                ),
            },
            {
                "day": "Sunday",
                "start_time": "09:00",
                "modality": "Stationary Bike",
                "type": "Zone 2",
                "duration_minutes": 60,
                "notes": "BLUF: Ride 60 minutes at steady Zone 2 effort.",
                "details": (
                    "BLUF: Easy Sunday endurance dose is a coaching choice.\n"
                    "Seiler 2010 informs low-intensity aerobic base work."
                ),
                "evidence_citation": "Seiler 2010 (polarized aerobic base)",
            },
        ],
    }


def make_plain_program() -> dict[str, Any]:
    """Return a valid program fixture without writing_standard opt-in."""
    prog = copy.deepcopy(make_ste_program())
    prog["PROGRAM_METADATA"].pop("writing_standard", None)
    return prog


def write_program_file(path: Path, program: dict[str, Any]) -> Path:
    """Serialize a program dictionary to a Python module on disk."""
    path.parent.mkdir(parents=True, exist_ok=True)
    body = "\n".join(
        f"{key} = {value!r}"
        for key, value in program.items()
        if key != "_file_path"
    )
    path.write_text(body + "\n", encoding="utf-8")
    return path
