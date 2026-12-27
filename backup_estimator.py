# Campus Computer Lab Help Desk - Backup Estimator
# Estimates the storage space and transfer time for a backup.

number_of_files = int(input("Number of files: "))
while number_of_files <= 0:
    print("Number of files must be greater than zero.")
    number_of_files = int(input("Number of files: "))

available_gb = float(input("Available storage (GB): "))
while available_gb <= 0:
    print("Available storage must be positive.")
    available_gb = float(input("Available storage (GB): "))

speed_mbps = float(input("Transfer speed (Mbps): "))
while speed_mbps <= 0:
    print("Transfer speed must be positive.")
    speed_mbps = float(input("Transfer speed (Mbps): "))

total_mb = 0
for file_number in range(1, number_of_files + 1):
    file_mb = float(input("Size of file " + str(file_number) + " (MB): "))
    while file_mb <= 0:
        print("File size must be positive.")
        file_mb = float(input("Re-enter file size (MB): "))
    total_mb = total_mb + file_mb

total_gb = total_mb / 1024
transfer_seconds = (total_mb * 8) / speed_mbps
transfer_minutes = transfer_seconds / 60

print("\n--- Backup Summary ---")
print("Total backup size (MB):", round(total_mb, 2))
print("Total backup size (GB):", round(total_gb, 2))
print("Estimated transfer time (seconds):", round(transfer_seconds, 2))
print("Estimated transfer time (minutes):", round(transfer_minutes, 2))
if transfer_seconds < 60:
    print("Transfer category: short")
elif transfer_seconds <= 600:
    print("Transfer category: moderate")
else:
    print("Transfer category: long")

if total_gb <= available_gb:
    remaining_gb = available_gb - total_gb
    print("Storage result: FITS")
    print("Remaining storage (GB):", round(remaining_gb, 2))

    # Extra feature: warn when the backup will leave very little free space.
    if remaining_gb <= available_gb * 0.10:
        print("LOW STORAGE WARNING: 10% or less of the available storage will remain.")
    else:
        print("Storage space is sufficient after the backup.")
else:
    shortfall_gb = total_gb - available_gb
    print("Storage result: DOES NOT FIT")
    print("Additional storage needed (GB):", round(shortfall_gb, 2))
