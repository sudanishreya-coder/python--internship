
class Campaign:
    def __init__(self, name, platform, budget, revenue):
        self.name = name
        self.platform = platform
        self.__budget = budget
        self.revenue = revenue

    @property
    def budget(self):
        return self.__budget

    @budget.setter
    def budget(self, value):
        if value < 0:
            raise ValueError("Budget cannot be negative")
        self.__budget = value

    def describe(self):
        return f"{self.name} ({self.platform})"

    def display(self):
        print(f"Campaign Name : {self.name}")
        print(f"Platform      : {self.platform}")
        print(f"Budget        : ₹{self.budget}")
        print(f"Revenue       : ₹{self.revenue}")


# SEO Campaign Class
class SEOCampaign(Campaign):
    def __init__(self, name, platform, budget, revenue,
                 keywords_tracked, avg_position):

        super().__init__(name, platform, budget, revenue)

        self.keywords_tracked = keywords_tracked
        self.avg_position = avg_position

    def describe(self):
        return (
            f"SEO Campaign: {self.name} | "
            f"Keywords: {self.keywords_tracked} | "
            f"Avg Position: {self.avg_position}"
        )


# Social Campaign Class
class SocialCampaign(Campaign):
    def __init__(self, name, platform, budget, revenue,
                 followers_gained, posts_per_week):

        super().__init__(name, platform, budget, revenue)

        self.followers_gained = followers_gained
        self.posts_per_week = posts_per_week

    def describe(self):
        return (
            f"Social Campaign: {self.name} | "
            f"Followers Gained: {self.followers_gained} | "
            f"Posts Per Week: {self.posts_per_week}"
        )


# Client Class
class Client:
    def __init__(self, name):
        self.name = name
        self.campaigns = []

    def add_campaign(self, campaign):
        self.campaigns.append(campaign)

    def total_spend(self):
        return sum(campaign.budget for campaign in self.campaigns)

    def total_revenue(self):
        return sum(campaign.revenue for campaign in self.campaigns)
