our_keywords = {
    "python", "java", "html", "css", "javascript",
    "php", "mysql", "django", "flask", "react",
    "angular", "seo", "marketing", "design",
    "wordpress", "bootstrap", "linux", "git",
    "cloud", "testing"
}

competitor_keywords = {
    "python", "java", "html", "css", "c",
    "c++", "nodejs", "php", "mysql", "seo",
    "content", "social", "design", "wordpress",
    "aws", "azure", "docker", "git",
    "testing", "analytics"
}

print("Common Keywords:")
print(our_keywords & competitor_keywords)

print("\nCompetitor Keywords (Our Gap):")
print(competitor_keywords - our_keywords)

print("\nKeywords Only We Have:")
print(our_keywords - competitor_keywords)