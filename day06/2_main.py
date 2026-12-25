
import utils

# 1. CTR
print("CTR:", utils.ctr(10, 1000))

# 2. CPC
print("CPC:", utils.cpc(500, 50))

# 3. CPL
print("CPL:", utils.cpl(1000, 20))

# 4. ROI
print("ROI:", utils.roi(15000, 10000))

# 5. Slugify
print("Slug:", utils.slugify("Best Python Course"))

# 6. Clean Keywords
keywords = ["Python", "SEO", "Python", " Digital Marketing "]
print("Keywords:", utils.clean_keywords(keywords))

# 7. Meta Title
print("Meta Title:", utils.meta_title_ok(
    "Learn Python Programming and Build Real Projects"
))

# 8. Word Count
print("Word Count:", utils.word_count(
    "Python functions make code reusable"
))
