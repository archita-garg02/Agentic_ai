from database.collections import (
    projects,
    skills,
    education,
    experience,
    certifications,
    contact,
    socials,
)

projects.delete_many({})
skills.delete_many({})
education.delete_many({})
experience.delete_many({})
certifications.delete_many({})
contact.delete_many({})
socials.delete_many({})

projects.insert_many([
    {
        "title": "AI Catering Assistant",
        "description": "Agentic AI system for finding and recommending caterers.",
        "tech_stack": [
            "Python",
            "FastAPI",
            "LangChain",
            "MongoDB",
            "Ollama"
        ],
        "github": "https://github.com/archita-garg02/AI-Catering-Assistant",
        "status": "Completed"
    },
    {
        "title": "TravelMate",
        "description": "React Native travel planner.",
        "tech_stack": [
            "React Native",
            "Firebase"
        ],
        "status": "In Progress"
    }
])

skills.insert_one({
    "programming": [
        "Python",
        "C++",
        "Java",
        "JavaScript"
    ],
    "frameworks": [
        "FastAPI",
        "React",
        "React Native"
    ],
    "databases": [
        "MongoDB",
        "ChromaDB"
    ],
    "ai": [
        "LangChain",
        "Agentic AI",
        "RAG"
    ]
})

education.insert_one({
    "degree": "B.Tech Computer Science",
    "college": "Your College Name",
    "graduation_year": 2027
})

experience.insert_one({
    "title": "AI Developer",
    "company": "Personal Projects",
    "description": "Built Agentic AI applications using LangChain and FastAPI."
})

certifications.insert_one({
    "name": "AWS Cloud Practitioner",
    "issuer": "AWS"
})

contact.insert_one({
    "email": "your_email@gmail.com",
    "phone": "+91XXXXXXXXXX",
    "location": "Haryana, India"
})

socials.insert_one({
    "github": "https://github.com/archita-garg02",
    "linkedin": "https://linkedin.com/in/your-linkedin"
})

print("Database seeded successfully.")