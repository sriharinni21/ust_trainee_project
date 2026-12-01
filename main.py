def get_batch_info():
    return {
        "batch_name": "Pod 17",
        "trainee_count": 5,
        "start_date": "2026-11-11"
    }

def main():
    print("UST Trainee Project")

    batch = get_batch_info()

    print("Batch:", batch["batch_name"])
    print("Trainee count:", batch["trainee_count"])
    print("Start date:", batch["start_date"])


if __name__ == "__main__":
    main()
    
"""UST Trainee Project -- Sprint 1 production CLI"""
