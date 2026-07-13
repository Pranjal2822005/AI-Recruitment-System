from models.matching_engine import calculate_match_score


student = {

"name":"Rahul",

"cgpa":9.1,

"skills":"Python, SQL, Machine Learning",

"projects":5,

"internships":2

}


job = {

"job_title":"AI Engineer",

"minimum_cgpa":7.5,

"required_skills":
"Python, SQL, Machine Learning"

}


score = calculate_match_score(
    student,
    job
)


print(score)