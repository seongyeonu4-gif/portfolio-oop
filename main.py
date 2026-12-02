import json
print("Portfolio Management System")

class Project:
    def __init__(self, title, year, description, link, tags):
        if not title:
            raise ValueError("Project title cannot be empty.")

        if not isinstance(year, int) or year <= 0:
            raise ValueError("Year must be a positive integer.")

        if not description:
            raise ValueError("Project description cannot be empty.")

        self.title = title
        self.year = year
        self.description = description
        self.link = link
        self.tags = tags
    def to_dict(self):
        return {
            "title": self.title,
            "year": self.year,
            "description": self.description,
            "link": self.link,
            "tags": self.tags
        }
      
# 프로젝트 객체 만들
project1 = Project(
    "APPLES_SERchers",
    2026,
    "Dialogue emotion prediction using inter-speaker emotional information.",
    "https://github.com/seongyeonu4-gif/APPLES_SERchers",
    ["AI", "NLP", "Deep Learning"]
)

project2 = Project(
    "Personal Website",
    2026,
    "A personal website built with HTML, CSS, and JavaScript.",
    "#",
    ["HTML", "CSS", "JavaScript"]
)
# -----------------------project Manager-------------------------
class ProjectManager:
    def __init__(self):
        self.projects = []

    def add_project(self, project):
        self.projects.append(project)
    def save_to_json(self, filename):
        data = [project.to_dict() for project in self.projects]

        with open(filename, "w", encoding="utf-8") as file:
            json.dump(data, file, ensure_ascii=False, indent=4)

manager = ProjectManager()

manager.add_project(project1)
manager.add_project(project2)

print(len(manager.projects))

#-------------------Project Filter------------------------
class ProjectFilter:
    def search(self, projects, keyword):
        keyword = keyword.lower()

        return [
            project for project in projects
            if keyword in project.title.lower()
            or keyword in project.description.lower()
        ]

    def filter_by_tag(self, projects, tag):
        return [
            project for project in projects
            if tag.lower() in [t.lower() for t in project.tags]
        ]

    def filter_projects(self, projects, keyword="", tag=""):
        result = projects

        if keyword:
            result = self.search(result, keyword)

        if tag:
            result = self.filter_by_tag(result, tag)

        return result

  #--------------객체 연결 및 실행----------------------------------
  # 객체 생성
manager = ProjectManager()
project_filter = ProjectFilter()

# 프로젝트 등록
manager.add_project(project1)
manager.add_project(project2)

# 검색 및 태그 필터링
results = project_filter.filter_projects(
    manager.projects,
    keyword="emotion",
    tag="AI"
)

# 검색 결과 출력
for project in results:
    print(project.title)


manager.save_to_json("projects.json")




#--------------------academic 구현--------------------
class Course:
    def __init__(self, name, credits, category, semester):
        self.name = name
        self.credits = credits
        self.category = category
        self.semester = semester

class Semester:
    def __init__(self, name):
        self.name = name
        self.courses = []

    def add_course(self, course):
        self.courses.append(course)

class GraduationRequirement:
    def __init__(self, category, required_credits):
        self.category = category
        self.required_credits = required_credits

    def check_remaining(self, completed_credits):
        return max(0, self.required_credits - completed_credits)


class CreditManager:
    def __init__(self):
        self.semesters = []
        self.requirements = []

    def add_semester(self, semester):
        self.semesters.append(semester)

    def add_requirement(self, requirement):
        self.requirements.append(requirement)

    def get_total_credits(self):
        total = 0

        for semester in self.semesters:
            for course in semester.courses:
                total += course.credits

        return total

