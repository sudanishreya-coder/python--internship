import csv
import utils
import os

input_file = "keywords.txt"
output_file = "cleaned_keywords.txt"

# Create sample keywords file if it does not exist
if not os.path.exists(input_file):
    sample_keywords = [
        "Python", "Java", "HTML", "CSS", "JavaScript",
        "Python", " Django", " Flask", "SQL", "Excel",
        "SEO", "Digital Marketing", "Content Writing",
        "React", "Angular", "Node.js", "PHP", "C++",
        "C", "Ruby", "Swift", "Kotlin", "Python",
        "Machine Learning", "AI", "Data Science",
        "Data Analysis", "Pandas", "NumPy", "Matplotlib",
        "Git", "GitHub", "Linux", "Windows", "Cloud",
        "AWS", "Azure", "Docker", "API", "JSON",
        "XML", "Bootstrap", "Tailwind", "WordPress",
        "Testing", "Automation", "Cyber Security",
        "Networking", "Database", "MongoDB", "SQLite"
    ]

    with open(input_file, "w", encoding="utf-8") as file:
        file.write("\n".join(sample_keywords))

# Read keywords
with open(input_file, "r", encoding="utf-8") as file:
    keywords = file.readlines()

# Clean using existing utils.py
cleaned_keywords = utils.clean_keywords(keywords)

# Write cleaned keywords
with open(output_file, "w", encoding="utf-8") as file:
    for keyword in cleaned_keywords:
        file.write(keyword + "\n")

print("Total keywords:", len(keywords))
print("Cleaned keywords:", len(cleaned_keywords))
print("File saved successfully!")