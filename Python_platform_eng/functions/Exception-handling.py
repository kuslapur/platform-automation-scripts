try:
    cpu = int(input("Enter the CPU speed in GHz: ")))

    if cpu > 80:
        print("CPU speed is too high!")
    else:
        print(f"CPU speed is {cpu} GHz")

except ValueError:
    print("Invalid input! Please enter a numeric value for CPU speed.")

finally:
    print("Execution completed.")

