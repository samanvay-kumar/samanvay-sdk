from samanvay_sdk import Client

Sam = Client()

print("\n🔹 Initializing Samanvay SDK")
print("--------------------------------------------------")
print("This test demonstrates the core methods exposed by the SDK.")
print("Each section prints structured information returned by the client.\n")

# --------------------------------------------------

print("🆔 IDENTITY")
print("Basic identity information:")
print("Name:")
print(Sam.get_name())

print("Full name:")
print(Sam.get_full_name())
print("--------------------------------------------------\n")

# --------------------------------------------------

print("🌐 SOCIAL AND DEVELOPER PROFILES")
print("Public profiles associated with the author:")
print("GitHub:")
print(Sam.get_github())

print("LinkedIn:")
print(Sam.get_linkedin())

print("Twitter / X:")
print(Sam.get_twitter())

print("LeetCode:")
print(Sam.get_leetcode())

print("Medium:")
print(Sam.get_medium())

print("Reddit:")
print(Sam.get_reddit())
print("--------------------------------------------------\n")

# --------------------------------------------------

print("🎓 EDUCATION")
print("Academic background:")
print(Sam.get_education())
print("--------------------------------------------------\n")

# --------------------------------------------------

print("👤 AUTHOR INFORMATION")
print("Brief overview of the author:")
print(Sam.get_author_info())
print("--------------------------------------------------\n")

# --------------------------------------------------

print("📦 SDK OVERVIEW")
print("Summary of the Samanvay SDK:")
print(Sam.about_sdk())
print("--------------------------------------------------\n")

print("✅ Execution completed successfully.")
