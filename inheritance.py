class PersonalInfo:
    def __init__(self, cid, name, dob, contact, email):
        self.cid = cid
        self.name = name
        self.dob = dob
        self.contact = contact
        self.email = email

    def display_personal(self):
        print("Candidate ID:", self.cid)
        print("Name:", self.name)
        print("DOB:", self.dob)
        print("Contact:", self.contact)
        print("Email:", self.email)


class Education(PersonalInfo):
    def __init__(self, cid, name, dob, contact, email, degree, university, year, cgpa):
        super().__init__(cid, name, dob, contact, email)
        self.degree = degree
        self.university = university
        self.year = year
        self.cgpa = cgpa

    def display_education(self):
        print("Degree:", self.degree)
        print("University:", self.university)
        print("Year:", self.year)
        print("CGPA:", self.cgpa)


class Experience(Education):
    def __init__(self, cid, name, dob, contact, email, degree, university, year, cgpa,
                 company, role, years, skills):
        super().__init__(cid, name, dob, contact, email, degree, university, year, cgpa)
        self.company = company
        self.role = role
        self.years = years
        self.skills = skills

    def display_experience(self):
        print("Company:", self.company)
        print("Role:", self.role)
        print("Experience:", self.years)
        print("Skills:", self.skills)


class CandidateProfile(Experience):

    def eligibility(self):
        if self.years > 5:
            return "Eligible for Senior Role"
        else:
            return "Eligible for Junior Role"

    def display_profile(self):
        self.display_personal()
        self.display_education()
        self.display_experience()
        print("Eligibility:", self.eligibility())


# main
c1 = CandidateProfile(1, "Koushik", "2000-05-12", "9876543210", "koushik@mail.com",
                      "BTech", "JNTU", 2022, 8.2,
                      "Texas", "Developer", 6, "Python")

c1.display_profile()