


print("MEDICAL DIAGNOSIS ASSISTANT")

fever = input("Do you have fever? (yes/no): ")
cough = input("Do you have cough? (yes/no): ")
headache = input("Do you have headache? (yes/no): ")
sneezing = input("Do you have sneezing? (yes/no): ")

if fever == "yes" and cough == "yes" and headache == "yes":
    print("Possible condition: Flu")

elif sneezing == "yes" and cough == "yes" and fever == "no":
    print("Possible condition: Common Cold")

elif fever == "yes" and headache == "yes":
    print("Possible condition: Viral Infection")

else:
    print("No matching condition found.")

print("Please consult a qualified doctor for diagnosis.")
