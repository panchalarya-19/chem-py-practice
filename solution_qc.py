print("== Solution Quality Control ==")
mass = float(input("Enter the Naoh mass (in g): "))
molecular_weight = 40.0

volume = float(input("Enter the volume of the solution (in L): "))

target_molarity = 0.5
tolerance = 0.05

if mass <= 0 or volume <= 0:
    print("Error: Mass and volume must be positive values.")
else:
    moles = mass / molecular_weight
    actual_molarity = moles / volume
devaiation = (abs(actual_molarity - target_molarity) / target_molarity) * 100

lower_limit = target_molarity*0.95
upper_limit = target_molarity*1.05

print("\n--QC Report--")
print(f"NAOH Mass: {mass:.2f} g")
print(f"Target Molarity: {target_molarity:.3f} M")
print(f"Actual Molarity: {actual_molarity:.3f} M")
print(f"Percentage Deviation: {devaiation:.2f}%")

print(f"Acceptable Range: {lower_limit:.3f} M - {upper_limit:.3f} M")

if lower_limit <= actual_molarity <= upper_limit:
    print("Solution quality is acceptable.")
else:
    print("Solution quality is not acceptable.")


