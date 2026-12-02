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
    def __init__(self, name, credits, category, semester,
                 status="completed", track=None):

        if not name:
            raise ValueError("Course name cannot be empty.")

        if not isinstance(credits, int) or credits <= 0:
            raise ValueError("Credits must be a positive integer.")

        if status not in ["completed", "in_progress"]:
            raise ValueError("Invalid course status.")

        if track not in [None, "BLS", "BA"]:
            raise ValueError("Invalid academic track.")

        self.name = name
        self.credits = credits
        self.category = category
        self.semester = semester
        self.status = status
        self.track = track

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
                if course.status == "completed":
                    total += course.credits

        return total
    
    def get_credits_by_category(self):
        credits = {}

        for semester in self.semesters:
            for course in semester.courses:
                if course.status == "completed":
                    if course.category not in credits:
                        credits[course.category] = 0

                    credits[course.category] += course.credits

        return credits
        
    def get_credits_by_track(self):
        credits = {"BLS": 0, "BA": 0}

        for semester in self.semesters:
            for course in semester.courses:
                if course.status == "completed" and course.track in credits:
                    credits[course.track] += course.credits
                
        return credits
        def get_graduation_status(self):
        track_credits = self.get_credits_by_track()
        result = {}

        for requirement in self.requirements:
            completed = track_credits.get(requirement.category, 0)

            result[requirement.category] = {
                "completed": completed,
                "required": requirement.required_credits,
                "remaining": requirement.check_remaining(completed),
                "satisfied": completed >= requirement.required_credits
            }

        return result
    
    def get_courses_by_semester(self):
        result = {}

        for semester in self.semesters:
            result[semester.name] = []

            for course in semester.courses:
                result[semester.name].append({
    "name": course.name,
    "credits": course.credits,
    "category": course.category,
    "status": course.status,
    "track": course.track
})

        return result    



def create_academic_data():
    manager = CreditManager()
    manager.add_requirement(GraduationRequirement("BLS", 18))
    manager.add_requirement(GraduationRequirement("BA", 18))

    # 2025-1
    semester1 = Semester("2025-1")

    semester1.add_course(Course("영어학개론(1)", 3, "1전공", "2025-1", track="BA"))
    semester1.add_course(Course("Critical Writing (General 1)", 2, "1전공", "2025-1"))
    semester1.add_course(Course("4차산업혁명과인성", 2, "교양", "2025-1"))
    semester1.add_course(Course("신입생세미나(ELLT)", 1, "교양", "2025-1"))
    semester1.add_course(Course("미네르바인문(1) 읽기와쓰기", 3, "교양", "2025-1"))
    semester1.add_course(Course("교양러시아어1", 3, "교양", "2025-1"))
    semester1.add_course(Course("컴퓨팅사고", 3, "교양", "2025-1"))

    manager.add_semester(semester1)
    
    # 2025-2
    semester2 = Semester("2025-2")

    semester2.add_course(Course("Critical Writing (General 2)", 2, "1전공", "2025-2"))
    semester2.add_course(Course("Interacting in Spoken English (2)", 2, "1전공", "2025-2"))
    semester2.add_course(Course("언어공학개론", 3, "1전공", "2025-2", 	track="BLS"))
    semester2.add_course(Course("미네르바인문(2) 읽기와토의·토론", 3, "교양", "2025-2"))
    semester2.add_course(Course("교양러시아어2", 3, "교양", "2025-2"))
    manager.add_semester(semester2)

    # 2026-1
    semester3 = Semester("2026-1")

    semester3.add_course(Course("고급영어문법", 3, "1전공", "2026-1", 	track="BA"))
    semester3.add_course(Course("Interacting in Spoken English (1)", 2, "1전공", "2026-1"))
    semester3.add_course(Course("데이터리터러시", 3, "교양", "2026-1"))
    semester3.add_course(Course("영화속의첨단과학", 2, "교양", "2026-1"))
    semester3.add_course(Course("HUFS Career Design", 1, "교양", "2026-1"))
    semester3.add_course(Course("컴퓨터수학", 3, "자선", "2026-1"))
    semester3.add_course(Course("영어학과 AI의 이해", 3, "기초", "2026-1"))

    manager.add_semester(semester3)

        # 2026-2 (In Progress)
    semester4 = Semester("2026-2")

    semester4.add_course(Course("마이크로프로세서및실습", 3, "이중전공", "2026-2", "in_progress"))
    semester4.add_course(Course("기계학습", 3, "이중전공", "2026-2", "in_progress"))
    semester4.add_course(Course("객체지향프로그래밍", 3, "이중전공", "2026-2", "in_progress"))
    semester4.add_course(Course("영어데이터분석", 3, "1전공", "2026-2", "in_progress", 	track="BLS"))
    semester4.add_course(Course("체육(필라테스)", 1, "교양", "2026-2", "in_progress"))
    semester4.add_course(Course("생활러시아어", 2, "교양", "2026-2", "in_progress"))
    semester4.add_course(Course("글로벌커뮤니케이션과영어", 3, "기초", "2026-2", "in_progress"))

    manager.add_semester(semester4)
    
    return manager

# Test Academic Management System

manager = create_academic_data()

import json

academic_data = {
    "total_credits": manager.get_total_credits(),
    "credits_by_category": manager.get_credits_by_category(),
    "credits_by_track": manager.get_credits_by_track(),
    "graduation_status": manager.get_graduation_status(),
    "courses_by_semester": manager.get_courses_by_semester()
}
with open("academic_data.json", "w", encoding="utf-8") as file:
    json.dump(academic_data, file, ensure_ascii=False, indent=4)

print("Academic data saved!")


print("취득 학점:", manager.get_total_credits())

print("영역별 취득 학점:")
print(manager.get_credits_by_category())

print("학기별 과목:")
print(manager.get_courses_by_semester())

print("졸업 요건 확인:")
print(manager.get_graduation_status())



