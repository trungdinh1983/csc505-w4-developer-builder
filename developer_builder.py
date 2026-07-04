# developer_builder.py
# Assignment: Builder Design Pattern – Developer Personality Traits


class Developer:
    # This is the object we are building
    # Each trait starts as empty (None)

    def __init__(self):
        self.adaptability  = None
        self.communication = None
        self.curiosity     = None

    def describe(self):
        # Print each trait and a total count
        print("\nBuilding your ideal developer...")
        print("-" * 52)
        print(f"Trait: Adaptability  – {self.adaptability}")
        print(f"Trait: Communication – {self.communication}")
        print(f"Trait: Curiosity     – {self.curiosity}")
        print("-" * 52)
        print("Total traits included: 3")
        print()


class DeveloperBuilder:
    # This class builds the Developer one trait at a time
    # Each method returns self so we can chain calls together

    def __init__(self):
        self.developer = Developer()

    def add_adaptability(self):
        self.developer.adaptability = "Enables flexibility in changing environments"
        return self

    def add_communication(self):
        self.developer.communication = "Enhances team collaboration and clarity"
        return self

    def add_curiosity(self):
        self.developer.curiosity = "Drives exploration of new tools and techniques"
        return self

    def build(self):
        # Return the finished Developer object
        return self.developer


# Build and print
my_developer = (
    DeveloperBuilder()
    .add_adaptability()
    .add_communication()
    .add_curiosity()
    .build()
)

my_developer.describe()
